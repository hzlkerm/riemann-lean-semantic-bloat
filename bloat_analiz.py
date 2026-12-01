import os
import re
import time
from concurrent.futures import ProcessPoolExecutor

PATTERNS = {
    "any_geom": re.compile(r"\banyGeometry\b"),
    "sext_none": re.compile(r"\bSExt\.none\b"),
    "geo_cl": re.compile(r"\bgeoCl\b"),
    "punit": re.compile(r"\bPUnit\b"),
    "geo_struct": re.compile(r"\b(OAt|OX|GeoP|SExt)\b"),
    "theorem_def": re.compile(r"^\s*(theorem|lemma|def|structure)\b")
}

def dosya_tara(dosya_yolu):
    try:
        with open(dosya_yolu, "r", encoding="utf-8", errors="ignore") as f:
            icerik = f.read()
    except Exception:
        return None

    temiz = re.sub(r"/-.*?-/", "", icerik, flags=re.DOTALL)
    satirlar = [re.sub(r"--.*", "", s).strip() for s in temiz.splitlines()]
    dolu_satirlar = [s for s in satirlar if s]

    sayac = {k: 0 for k in PATTERNS}
    sayac["satir"] = len(dolu_satirlar)
    sayac["dosya"] = 1

    for s in dolu_satirlar:
        for k, pat in PATTERNS.items():
            if pat.search(s):
                sayac[k] += 1

    sayac["bos_dosya"] = 1 if (sayac["any_geom"] > 0 or sayac["sext_none"] > 0) else 0
    sayac["geo_dosya"] = 1 if sayac["geo_struct"] > 0 else 0
    return sayac

def ana_program():
    baslangic = time.time()
    lean_dosyalari = []
    for kok, _, dosyalar in os.walk("."):
        for d in dosyalar:
            if d.endswith(".lean"):
                lean_dosyalari.append(os.path.join(kok, d))

    toplam = {k: 0 for k in list(PATTERNS.keys()) + ["satir", "dosya", "bos_dosya", "geo_dosya"]}

    with ProcessPoolExecutor() as executor:
        for sonuc in executor.map(dosya_tara, lean_dosyalari, chunksize=500):
            if sonuc:
                for k in toplam:
                    toplam[k] += sonuc[k]

    sure = time.time() - baslangic
    geo_oran = (toplam["bos_dosya"] / toplam["geo_dosya"] * 100) if toplam["geo_dosya"] else 0
    genel_oran = (toplam["bos_dosya"] / toplam["dosya"] * 100) if toplam["dosya"] else 0

    print(f"Elapsed: {sure:.2f}s | Files: {toplam['dosya']:,} | Clean LOC: {toplam['satir']:,}")
    print(f"Geo Files: {toplam['geo_dosya']:,} | Emptied Geo Files: {toplam['bos_dosya']:,} ({geo_oran:.2f}%)")
    print(f"Overall Emptied Ratio: {genel_oran:.2f}% | anyGeometry: {toplam['any_geom']} | SExt.none: {toplam['sext_none']} | PUnit: {toplam['punit']:,}")

if __name__ == "__main__":
    ana_program()
