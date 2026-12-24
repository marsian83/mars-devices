import csv
import glob
import gzip
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = os.path.join(ROOT, "sources")
COLUMNS = ["id", "brand", "product", "category", "year", "tier", "extension", "fastpair_ids",
           "other_ids", "id_source", "notes", "origin"]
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
    found = set()
    for i in text.split(";"):
        i = i.strip().upper().removeprefix("0X")
        if re.fullmatch(r"[0-9A-F]{1,6}", i):
            found.add(f"0x{int(i, 16):06X}")
        elif i:
            print(f"not a Fast Pair id: {i}", file=sys.stderr)
    return found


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
    assign_ids(rows)
    assign_extensions(rows)
    add_more_ids(rows)
    out = os.path.join(ROOT, "devices.csv")
    with open(out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    write_index(rows)
    tiers = {}
    for r in rows:
        tiers[r["tier"] or "unrated"] = tiers.get(r["tier"] or "unrated", 0) + 1
    print(f"{len(rows)} products -> {out}", dict(sorted(tiers.items())), file=sys.stderr)


def slug(text):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower().replace("+", " plus "))).strip("-")


def assign_ids(rows):
    old = os.path.join(ROOT, "devices.csv")
    known = {}
    if os.path.exists(old):
        for row in csv.DictReader(open(old, newline="")):
            if row.get("id"):
                known[(row["brand"], row["product"])] = row["id"]
    kept = os.path.join(SOURCES, "ids.csv")
    if os.path.exists(kept):
        for row in csv.DictReader(open(kept, newline="")):
            known[(row["brand"], row["product"])] = row["id"]
    taken = set(known.values())
    for row in rows:
        row["id"] = known.get((row["brand"], row["product"]), "")
    given = [row["id"] for row in rows if row["id"]]
    twice = sorted({i for i in given if given.count(i) > 1})
    if twice:
        sys.exit(f"ids given to two products: {', '.join(twice)}")
    for row in rows:
        if row["id"]:
            continue
        base = slug(row["product"])
        if not base.startswith(slug(row["brand"])):
            base = f"{slug(row['brand'])}-{base}"
        candidate, n = base, 2
        while candidate in taken:
            candidate, n = f"{base}-{n}", n + 1
        row["id"] = candidate
        taken.add(candidate)


def add_more_ids(rows):
    by_id = {row["id"]: row for row in rows}
    for more in csv.DictReader(open(os.path.join(SOURCES, "more-ids.csv"), newline="")):
        row = by_id.get(more["id"])
        if not row:
            sys.exit(f"more-ids.csv names {more['id']}, which isn't a product")
        for column, text in (("other_ids", more["other_ids"]), ("id_source", more["source"])):
            row[column] = "; ".join([row[column], text]) if row[column] and column == "id_source" \
                else ";".join(t for t in (row[column], text) if t)


def assign_extensions(rows):
    rules = {}
    for rule in csv.DictReader(open(os.path.join(SOURCES, "extensions.csv"), newline="")):
        for category in rule["categories"].split(";"):
            rules[(rule["brand"], category)] = rule["extension"]
    for row in rows:
        row["extension"] = rules.get((row["brand"], row["category"]), "")


COLOUR_SCHEMES = {"fastpair", "apple", "samsung"}
UNIQUE_SCHEMES = {"fastpair", "apple", "samsung", "pid", "btpid"}


def built_extensions():
    built = {}
    for rule in csv.DictReader(open(os.path.join(SOURCES, "extensions.csv"), newline="")):
        if rule["built"] != "no":
            products = built.setdefault((rule["brand"], rule["extension"]), set())
            products.update(i.strip() for i in rule["built"].split(";"))
    return built


def built_for(row, built):
    products = built.get((row["brand"], row["extension"]), ())
    return "yes" in products or row["id"] in products


def service_rules():
    rules = csv.DictReader(open(os.path.join(SOURCES, "extensions.csv"), newline=""))
    found = [(uuid.strip().lower(), rule)
             for rule in rules if rule["built"] != "no" and rule.get("listed_only") != "yes"
             for uuid in rule["services"].split(";") if uuid.strip()]
    uuids = [uuid for uuid, _ in found]
    twice = sorted({uuid for uuid in uuids if uuids.count(uuid) > 1})
    if twice:
        sys.exit(f"services listed twice: {', '.join(twice)}")
    return found


def service_lines(services, brands, categories, extensions):
    lines = []
    for uuid, rule in services:
        kinds = [kind for kind in rule["categories"].split(";") if kind in categories]
        lines.append([uuid, brands.index(rule["brand"]), extensions.index(rule["extension"]),
                      [categories.index(kind) for kind in kinds]])
    return lines


def product_key(key):
    return re.sub(r"^(apple:0x[0-9A-F]{4})/0x[0-9A-F]{2}$", r"\1", key)


def colour_lines(rows):
    at = {row["id"]: n for n, row in enumerate(rows)}
    lines, taken = [], set()
    for colour in csv.DictReader(open(os.path.join(SOURCES, "colours.csv"), newline="")):
        folder = f"{colour['id']}/{colour['colour']}"
        if colour["id"] not in at:
            sys.exit(f"colours.csv names {colour['id']}, which isn't a product")
        if not re.fullmatch(r"[a-z0-9-]+", colour["colour"]):
            sys.exit(f"{folder}: a colour is lower-case letters, digits and dashes")
        row, keys = rows[at[colour["id"]]], [k for k in colour["keys"].split(";") if k]
        known = {f"fastpair:{i[2:]}" for i in ids(row["fastpair_ids"])} | set(row["other_ids"].split(";"))
        unread = [k for k in keys if k.split(":", 1)[0] not in COLOUR_SCHEMES]
        if unread:
            sys.exit(f"{folder}: {', '.join(unread)}: only {', '.join(sorted(COLOUR_SCHEMES))} keys pick a colour")
        wrong = [k for k in keys if product_key(k) not in known or k in taken]
        if wrong or not keys:
            sys.exit(f"{folder}: {', '.join(wrong) or 'no keys'}: not the product's, or taken by another colour")
        taken.update(keys)
        if pictures(folder) == 2:
            lines.append([at[colour["id"]], colour["colour"], keys])
    return lines


def pictures(folder):
    has = [os.path.exists(os.path.join(ROOT, "art", folder, name))
           for name in ("still.webp", "intro.avif")]
    if has[1] and not has[0]:
        sys.exit(f"{folder} has an intro and no still")
    return sum(has)


def write_index(rows):
    services = service_rules()
    brands = sorted({r["brand"] for r in rows} | {rule["brand"] for _, rule in services})
    categories = sorted({r["category"] for r in rows})
    built = built_extensions()
    rows = [dict(r, extension=r["extension"] if built_for(r, built) else "") for r in rows]
    extensions = sorted({r["extension"] for r in rows if r["extension"]} |
                        {rule["extension"] for _, rule in services})
    products, keys, clashes = [], {}, []
    for n, row in enumerate(rows):
        products.append([row["id"], brands.index(row["brand"]), row["product"],
                         categories.index(row["category"]), int(row["tier"] or 0),
                         extensions.index(row["extension"]) + 1 if row["extension"] else 0,
                         pictures(row["id"])])
        found = [f"fastpair:{i}" for i in ids(row["fastpair_ids"])] + \
                [i.strip() for i in row["other_ids"].split(";") if i.strip()]
        for k in found:
            scheme, value = k.split(":", 1)
            if scheme == "fastpair":
                value = value[2:]
            owners = keys.setdefault(scheme, {}).setdefault(value, [])
            if owners and scheme in UNIQUE_SCHEMES:
                clashes.append((k, rows[owners[0]]["id"], row["id"]))
                continue
            owners.append(n)
    for scheme in keys.values():
        for value, owners in scheme.items():
            scheme[value] = owners[0] if len(owners) == 1 else owners
    index = {"version": 1, "brands": brands, "categories": categories, "extensions": extensions,
             "fields": ["id", "brand", "name", "category", "tier", "extension", "picture"],
             "products": products,
             "colours": colour_lines(rows),
             "services": service_lines(services, brands, categories, extensions),
             "keys": {s: dict(sorted(v.items())) for s, v in sorted(keys.items())}}
    data = json.dumps(index, separators=(",", ":"), ensure_ascii=False).encode()
    with open(os.path.join(ROOT, "index.json"), "wb") as f:
        f.write(data)
    for k, a, b in clashes:
        print(f"clash: {k} is {a}, also claimed by {b}", file=sys.stderr)
    count = sum(len(v) for v in keys.values())
    print(f"index.json: {len(data) // 1024} KB, {len(gzip.compress(data)) // 1024} KB gzipped, "
          f"{count} keys", file=sys.stderr)


if __name__ == "__main__":
    main()
