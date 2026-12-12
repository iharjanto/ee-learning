#!/usr/bin/env python3
"""Validasi: kurikulum K.json | rps R.json K.json | pertemuan P.json K.json  [--draf]"""
import json, os, sys, collections

SKEMA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schemas")
galat, catatan = [], []

def muat(p): return json.load(open(p, encoding="utf-8"))

def skema(data, nama):
    try:
        import jsonschema
    except ImportError:
        catatan.append("paket jsonschema tidak terpasang; pemeriksaan skema dilewati"); return
    v = jsonschema.Draft202012Validator(muat(os.path.join(SKEMA, nama + ".schema.json")))
    for e in v.iter_errors(data):
        galat.append(f"skema {'/'.join(map(str, e.path))}: {e.message[:200]}")

def indeks(mk):
    return {s["kode"]: dict(s, cpmk=c["kode"], cpl=c["cpl"]) for c in mk["cpmk"] for s in c["sub_cpmk"]}

def cek_kurikulum(d):
    kpl = {p["kode"] for p in d["pl"]}; kcpl = {c["kode"] for c in d["cpl"]}
    for c in d["cpl"]:
        if not set(c["pl"]) <= kpl: galat.append(f"{c['kode']}: PL tidak dikenal")
    for m in d["matakuliah"]:
        n = f"{m['kode']} {m['nama']}"
        dari = {c["cpl"] for c in m["cpmk"]}
        for x in dari - kcpl: galat.append(f"{n}: CPL tidak dikenal {x}")
        if dari != set(m["cpl"]):
            catatan.append(f"{n}: CPL matakuliah {sorted(m['cpl'])} beda dengan CPL pada CPMK {sorted(dari)}")
        total = sum(s["bobot"] for c in m["cpmk"] for s in c["sub_cpmk"])
        if total != 100: catatan.append(f"{n}: total bobot {total}, bukan 100")
        for c in m["cpmk"]:
            if not c["sub_cpmk"]: galat.append(f"{n}: {c['kode']} tanpa Sub-CPMK")
        desk = collections.Counter(s["deskripsi"] for c in m["cpmk"] for s in c["sub_cpmk"])
        if any(v > 1 for v in desk.values()): catatan.append(f"{n}: ada deskripsi Sub-CPMK yang sama persis")
        kode = collections.Counter(s["kode"] for c in m["cpmk"] for s in c["sub_cpmk"])
        if any(v > 1 for v in kode.values()): galat.append(f"{n}: kode Sub-CPMK ganda")

def cari_mk(d, kode):
    mk = next((m for m in d["matakuliah"] if m["kode"] == kode), None)
    if not mk: raise SystemExit(f"GALAT: matakuliah {kode} tidak ada di kurikulum")
    return mk

def cek_tautan(label, obj, idx):
    subs = obj.get("sub_cpmk", [])
    for s in subs:
        if s not in idx: galat.append(f"{label}: Sub-CPMK {s} bukan milik matakuliah ini")
    ada = [idx[s] for s in subs if s in idx]
    for f in ("cpmk", "cpl"):
        if set(obj.get(f, [])) != {x[f] for x in ada}:
            galat.append(f"{label}: daftar {f.upper()} tidak cocok dengan Sub-CPMK (harus {sorted({x[f] for x in ada})})")

def cek_rps(r, d, draf):
    idx = indeks(cari_mk(d, r["kode_mk"]))
    urut = [p["minggu"] for p in r["pertemuan"]]
    if urut != list(range(1, len(urut) + 1)): galat.append("nomor minggu tidak berurutan mulai 1")
    awal, nilai = {}, collections.defaultdict(float)
    for p in r["pertemuan"]:
        lab = f"minggu {p['minggu']}"
        cek_tautan(lab, p, idx)
        if p["jenis"] == "kuliah":
            for s in p["sub_cpmk"]: awal.setdefault(s, p["minggu"])
            if not draf and "ISI" in json.dumps(p, ensure_ascii=False).split('"'): galat.append(f"{lab}: masih ada 'ISI'")
    for p in r["pertemuan"]:
        for a in p["asesmen"]:
            s = a["sub_cpmk"]; nilai[s] += a["bobot"]
            if s not in idx: galat.append(f"minggu {p['minggu']}: asesmen Sub-CPMK asing {s}"); continue
            if a["jenis"] != idx[s]["jenis_nilai"]:
                galat.append(f"minggu {p['minggu']}: jenis {a['jenis']} untuk {s}, kurikulum: {idx[s]['jenis_nilai']}")
            if s not in awal or awal[s] > p["minggu"]:
                galat.append(f"minggu {p['minggu']}: {s} dinilai sebelum diajarkan")
    for s, x in idx.items():
        if s not in awal: galat.append(f"{s} tidak pernah diajarkan")
        if abs(nilai[s] - x["bobot"]) > 1e-6: galat.append(f"{s}: bobot di RPS {nilai[s]:g}, kurikulum {x['bobot']}")

def cek_pertemuan(p, d):
    idx = indeks(cari_mk(d, p["kode_mk"]))
    cek_tautan("pertemuan", p, idx)
    ids = {i["id"] for i in p["indikator"]}
    for i in p["indikator"]:
        if i["sub_cpmk"] not in p["sub_cpmk"]: galat.append(f"{i['id']}: Sub-CPMK di luar pertemuan")
    for s in set(p["sub_cpmk"]) - {i["sub_cpmk"] for i in p["indikator"]}: galat.append(f"{s}: belum punya indikator")
    for bagian, nama in (("uraian", "diajarkan"), ("latihan", "dilatih")):
        pakai = {x for u in p[bagian] for x in u["indikator"]}
        for x in ids - pakai: galat.append(f"{x}: belum {nama}")
        for x in pakai - ids: galat.append(f"{bagian}: indikator asing {x}")
    for r in p["referensi"]:
        if not r["terverifikasi"]: catatan.append(f"referensi belum diverifikasi: {r['teks'][:80]}")

def main():
    a = [x for x in sys.argv[1:] if x != "--draf"]
    if len(a) < 2 or a[0] not in ("kurikulum", "rps", "pertemuan") or (a[0] != "kurikulum" and len(a) < 3):
        raise SystemExit(__doc__)
    data = muat(a[1])
    skema(data, a[0])
    if not galat:
        if a[0] == "kurikulum": cek_kurikulum(data)
        elif a[0] == "rps": cek_rps(data, muat(a[2]), "--draf" in sys.argv)
        else: cek_pertemuan(data, muat(a[2]))
    for c in catatan: print("CATATAN", c)
    for g in galat: print("GALAT", g)
    print(f"{len(galat)} galat, {len(catatan)} catatan")
    sys.exit(1 if galat else 0)

if __name__ == "__main__":
    main()
