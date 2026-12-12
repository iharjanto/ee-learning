#!/usr/bin/env python3
"""Kerangka RPS: bagi Sub-CPMK ke minggu kuliah sesuai bobot. Topik dll. masih 'ISI'."""
import argparse, json

def bagi(subs, minggu):
    """Petakan daftar sub ke daftar minggu; tiap minggu dapat >=1 sub, tiap sub >=1 minggu."""
    if not subs: return {m: [] for m in minggu}
    if len(subs) >= len(minggu):
        hasil = {m: [] for m in minggu}
        for i, s in enumerate(subs): hasil[minggu[i * len(minggu) // len(subs)]].append(s)
        return hasil
    n = [1] * len(subs)
    for _ in range(len(minggu) - len(subs)):
        i = max(range(len(subs)), key=lambda j: subs[j]["bobot"] / n[j]); n[i] += 1
    urut = [s for s, k in zip(subs, n) for _ in range(k)]
    return {m: [s] for m, s in zip(minggu, urut)}

def susun(mk, total=16):
    tengah = total // 2
    subs = [dict(s, cpmk=c["kode"], cpl=c["cpl"]) for c in mk["cpmk"] for s in c["sub_cpmk"]]
    awal_akhir = [s for s in subs if s["jenis_nilai"] != "UAS"]
    uas = [s for s in subs if s["jenis_nilai"] == "UAS"]
    uts_terakhir = max((i for i, s in enumerate(awal_akhir) if s["jenis_nilai"] == "UTS"), default=-1)
    a, b = awal_akhir[:uts_terakhir + 1], awal_akhir[uts_terakhir + 1:]
    separuh = sum(s["bobot"] for s in subs) / 2
    while b and (not a or sum(s["bobot"] for s in a) + b[0]["bobot"] <= separuh): a.append(b.pop(0))
    b += uas
    if not b and len(a) > 1: b = [a.pop()]
    peta = {**bagi(a, list(range(1, tengah))), **bagi(b or a[-1:], list(range(tengah + 1, total)))}
    terakhir = {s["kode"]: m for m, l in peta.items() for s in l}
    pertemuan = []
    for m in range(1, total + 1):
        jenis = "uts" if m == tengah else "uas" if m == total else "kuliah"
        ajar = peta.get(m, [])
        if jenis == "kuliah":
            nilai = [s for s in ajar if terakhir[s["kode"]] == m and s["jenis_nilai"] not in ("UTS", "UAS")]
        else:
            nilai = [s for s in subs if s["jenis_nilai"] == jenis.upper()]
        ref = ajar if jenis == "kuliah" else nilai
        p = {"minggu": m, "jenis": jenis,
             "sub_cpmk": [s["kode"] for s in ref],
             "cpmk": sorted({s["cpmk"] for s in ref}), "cpl": sorted({s["cpl"] for s in ref}),
             "asesmen": [{"sub_cpmk": s["kode"], "jenis": s["jenis_nilai"], "bobot": s["bobot"]} for s in nilai]}
        if jenis == "kuliah":
            p.update({"topik": "ISI", "indikator": ["ISI"], "bahan_kajian": ["ISI"], "metode": ["ISI"], "referensi": ["ISI"],
                      "waktu_menit": {"tatap_muka": 50 * mk["sks_teori"], "terstruktur": 60 * mk["sks_teori"],
                                      "mandiri": 60 * mk["sks_teori"], "praktik": 170 * mk["sks_praktik"]}})
        pertemuan.append(p)
    return {"kode_mk": mk["kode"], "nama_mk": mk["nama"], "sks": mk["sks"], "status": "draf", "pertemuan": pertemuan}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("kurikulum"); ap.add_argument("kode_mk")
    ap.add_argument("--pertemuan", type=int, default=16); ap.add_argument("-o", "--out", default="rps.json")
    a = ap.parse_args()
    d = json.load(open(a.kurikulum, encoding="utf-8"))
    mk = next((m for m in d["matakuliah"] if m["kode"] == a.kode_mk), None)
    if not mk: raise SystemExit("Kode matakuliah tidak ada di kurikulum")
    json.dump(susun(mk, a.pertemuan), open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(a.out)
