import csv
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = os.path.join(ROOT, "sources")
COLUMNS = ["brand", "product", "category", "year", "tier", "fastpair_ids", "other_ids",
           "id_source", "notes", "origin"]
CATEGORY = {"TRUE_WIRELESS_HEADPHONES": "earbuds", "HEADPHONES": "headphones",
            "SPEAKER": "speaker", "WEAR_OS": "watch", "WEARABLE": "watch", "11": "tracker",
            "INPUT_DEVICE": "input", "17": "mouse", "16": "other"}
BRANDS = [("harman", "JBL"), ("jbl", "JBL"), ("sony", "Sony"), ("google", "Google"),
          ("anker", "Anker Soundcore"), ("realme", "Realme"), ("nothing", "Nothing"),
          ("skullcandy", "Skullcandy"), ("audio-technica", "Audio-Technica"),
          ("xiaomi", "Xiaomi"), ("lg ", "LG"), ("oppo", "OPPO"), ("zound", "Marshall"),
          ("marshall", "Marshall"), ("earfun", "EarFun"), ("bose", "Bose"), ("jabra", "Jabra"),
          ("imagine marketing", "boAt"), ("oneplus", "OnePlus"), ("teufel", "Teufel"),
          ("jlab", "JLab"), ("fitbit", "Fitbit"), ("bang", "Bang & Olufsen")]


def key(brand, product):
    text = f"{product}".lower()
    for word in (brand.lower(), "true wireless", "tws", "wireless", "the "):
        text = text.replace(word, " ")
    return re.sub(r"[^a-z0-9+]", "", text)


def brand_of(manufacturer, name):
    text = f"{manufacturer} {name}".lower()
    for needle, brand in BRANDS:
        if needle in text:
            return brand
    return manufacturer.strip().title() or "Unknown"


def ids(text):
    return {i.strip().upper().replace("0X", "0x") for i in text.split(";") if i.strip()}


def research_rows():
    for path in sorted(glob.glob(os.path.join(SOURCES, "research", "*.csv"))):
        for row in csv.DictReader(open(path, newline="")):
            row = {c: (row.get(c) or "").strip() for c in COLUMNS}
            row["origin"] = os.path.basename(path)[:-4]
            if row["product"]:
                yield row


STILL_OWNED = re.compile(r"supersed|replaced|is current|is the one that sells|is the seller|"
                         r"top sellers are|legacy|model replaces|2021 model", re.I)
SKIP_MISSING = re.compile(r"apple watch", re.I)


def apply_tier_changes(rows):
    path = os.path.join(SOURCES, "tier-changes.csv")
    if not os.path.exists(path):
        return
    index = {(r["brand"], r["product"]): r for r in rows}
    for change in csv.DictReader(open(path, newline="")):
        brand, product, tier = change["brand"], change["product"], change["new_tier"]
        reason = change["reason"]
        if reason.lower().startswith("missing"):
            if SKIP_MISSING.search(product):
                continue
            category = next((c for c in ("earbuds", "headphones", "speaker", "watch", "band",
                                         "controller") if c in reason.lower()), "other")
            year = (re.findall(r"20\d\d", reason) or [""])[0]
            rows.append({"brand": brand, "product": product, "category": category,
                         "year": year, "tier": tier, "fastpair_ids": "", "other_ids": "",
                         "id_source": change["source"], "notes": "", "origin": "tier-check"})
            continue
        row = index.get((brand, product))
        if not row:
            continue
        if row["tier"] == "1" and tier > "1" and STILL_OWNED.search(reason):
            row["notes"] = (row["notes"] + "; " if row["notes"] else "") + "kept tier 1: still widely owned"
            continue
        row["tier"] = tier


def main():
    merged = {}
    by_id = {}
    for row in research_rows():
        k = (row["brand"].lower(), key(row["brand"], row["product"]))
        if k in merged:
            old = merged[k]
            old["fastpair_ids"] = ";".join(sorted(ids(old["fastpair_ids"]) | ids(row["fastpair_ids"])))
            old["tier"] = min(old["tier"] or "3", row["tier"] or "3")
            continue
        merged[k] = row
    for row in merged.values():
        for i in ids(row["fastpair_ids"]):
            by_id[i] = row

    leftovers = {}
    for row in csv.DictReader(open(os.path.join(SOURCES, "fast-pair-models.csv"), newline="")):
        hex_id = f"0x{int(row['Model ID']):06X}"
        if hex_id in by_id:
            continue
        brand = brand_of(row["Manufacturer"], row["Device name"])
        k = (brand.lower(), key(brand, row["Device name"]))
        if k in merged:
            target = merged[k]
            target["fastpair_ids"] = ";".join(sorted(ids(target["fastpair_ids"]) | {hex_id}))
            continue
        entry = leftovers.setdefault(k, {
            "brand": brand, "product": row["Device name"].strip(),
            "category": CATEGORY.get(row["Device type"], "other"), "year": "", "tier": "",
            "fastpair_ids": "", "other_ids": "", "id_source": "fast-pair-models.csv", "notes": "",
            "origin": "base"})
        entry["fastpair_ids"] = ";".join(sorted(ids(entry["fastpair_ids"]) | {hex_id}))

    rows = list(merged.values()) + list(leftovers.values())
    apply_tier_changes(rows)
    rows.sort(key=lambda r: (r["tier"] or "9", r["brand"].lower(), r["product"].lower()))
    out = os.path.join(ROOT, "devices.csv")
    with open(out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    tiers = {}
    for r in rows:
        tiers[r["tier"] or "unrated"] = tiers.get(r["tier"] or "unrated", 0) + 1
    print(f"{len(rows)} products -> {out}", dict(sorted(tiers.items())), file=sys.stderr)


main()
