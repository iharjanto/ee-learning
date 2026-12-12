#!/usr/bin/env python3
"""Ubah ekspor kurikulum (2 xlsx) menjadi JSON. Data disalin apa adanya."""
import argparse, json, re
import openpyxl

def teks(v): return "" if v is None else str(v).strip()
def daftar(v, pemisah=","): return [x.strip() for x in teks(v).split(pemisah) if x.strip()]

def baris(ws):
    rows = list(ws.iter_rows(values_only=True))
    for i, r in enumerate(rows):
        h = [teks(c).upper() for c in r]
        if "KODE MK" in h or "KODE CPL" in h or "KODE PL" in h:
            return [dict(zip(h, x)) for x in rows[i+1:] if any(c is not None for c in x)]
    raise SystemExit(f"Baris judul tidak ditemukan di lembar {ws.title}")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("kurikulum"); ap.add_argument("data_mk")
    ap.add_argument("-o", "--out", default="kurikulum.json"); ap.add_argument("--peta")
    a = ap.parse_args()
    k = openpyxl.load_workbook(a.kurikulum, data_only=True)
    info = {teks(r["KODE MK"]): r for r in baris(openpyxl.load_workbook(a.data_mk, data_only=True).active)}
    peta = json.load(open(a.peta, encoding="utf-8"))["peta"] if a.peta else {}
    pl = [{"kode": teks(r["KODE PL"]), "nama": teks(r["NAMA PL (ID)"]), "deskripsi": teks(r["DESKRIPSI"])} for r in baris(k["PL"])]
    cpl = []
    for r in baris(k["CPL"]):
        kode = teks(r["KODE CPL"])
        cpl.append({"kode": kode, "aspek": teks(r["ASPEK"]), "deskripsi": teks(r["NAMA CPL (ID)"]),
                    "pl": daftar(r["PL TERKAIT (KODE)"]),
                    "padanan": peta.get(kode, {"fortei": None, "relasi": "belum-dipetakan", "catatan": ""})})
    mk, cur, cp = [], None, None
    for r in baris(k["MK-CPMK-SubCPMK"]):
        if r["KODE MK"]:
            kode = teks(r["KODE MK"]); d = info.get(kode, {})
            cur = {"kode": kode, "nama": teks(r["NAMA MK (ID)"]), "semester": int(r["SMT"]), "sks": int(r["SKS"]),
                   "sks_teori": int(d.get("SKS_T") or 0), "sks_praktik": int(d.get("SKS_P") or 0),
                   "prasyarat": daftar(d.get("PRASYARAT (WAJIB LULUS)"), ";"),
                   "konsentrasi": teks(d.get("KONSENTRASI")) or None,
                   "cpl": daftar(r["CPL MK"]), "cpmk": []}
            mk.append(cur); cp = None
        if r["KODE CPMK"]:
            cp = {"kode": teks(r["KODE CPMK"]), "cpl": teks(r["CPL CPMK"]), "deskripsi": teks(r["DESKRIPSI CPMK"]), "sub_cpmk": []}
            cur["cpmk"].append(cp)
        if r["KODE SUB-CPMK"]:
            cp["sub_cpmk"].append({"kode": teks(r["KODE SUB-CPMK"]), "deskripsi": teks(r["DESKRIPSI SUB-CPMK"]),
                                   "jenis_nilai": teks(r["JENIS NILAI"]), "bobot": r["BOBOT"] or 0})
    kode_kur = re.sub(r"-CPL-.*", "", cpl[0]["kode"])
    json.dump({"kode_kurikulum": kode_kur, "pl": pl, "cpl": cpl, "matakuliah": mk},
              open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{a.out}: {len(pl)} PL, {len(cpl)} CPL, {len(mk)} matakuliah")

if __name__ == "__main__":
    main()
