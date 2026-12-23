"""Build data/*.csv from archive/faostat-pesticides.csv.gz (FAOSTAT "Pesticides use").
    python3 scripts/build.py        (standard library only)

countries.csv  pesticides used in farming, one row per country and year, by main type and per hectare of cropland
regions.csv    FAO's totals for the world, continents, subregions and country groups
summary.csv    one row per country: the latest figure, the last official one, and the first

scripts/areas.csv says which kind each FAO area is, so a new or renamed area stops the build until someone
classes it. The build also stops if columns, items or units change, a key repeats, the world series has a gap or misses a
year other areas have, a world total jumps implausibly, the country list shrinks, or the countries don't add up
to FAO's world total.
"""
import csv, gzip, pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["Area Code", "Area Code (M49)", "Area", "Item Code", "Item", "Element Code", "Element", "Year Code", "Year",
          "Unit", "Value", "Flag", "Note"]
TONNES, PER_HA = ("5157", "Agricultural Use", "t"), ("5159", "Use per area of cropland", "kg/ha")
SERIES = {("1357", "5157"): ("total", "Pesticides (total)", TONNES), ("1320", "5157"): ("herbicides", "Herbicides", TONNES),
          ("1309", "5157"): ("insecticides", "Insecticides", TONNES), ("1331", "5157"): ("fungicides", "Fungicides and Bactericides", TONNES),
          ("1341", "5157"): ("growth", "Plant Growth Regulators", TONNES), ("1345", "5157"): ("rodenticides", "Rodenticides", TONNES),
          ("1355", "5157"): ("nes", "Other Pesticides nes", TONNES), ("1357", "5159"): ("per_ha", "Pesticides (total)", PER_HA)}
OTHERS = ("growth", "rodenticides", "nes")
STATUS = {"A": "official", "E": "estimated", "I": "imputed", "X": "external", "L": "missing"}
MIN_LAST, MIN_COUNTRIES = 2024, 200
FIRST_TOTAL = 1.807e6  # tonnes in 1990; far from this means the units changed
TOLERANCE = 0.10  # since 2018 FAO's world total allows for Australia, whose own figures it doesn't publish


def stop(msg):
    raise SystemExit(f"build: {msg}")


def fmt(v):
    return "" if v is None else f"{v:.2f}".rstrip("0").rstrip(".")


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


with open(ROOT / "scripts" / "areas.csv", newline="", encoding="utf-8") as f:
    areas = {int(r["fao_code"]): r for r in csv.DictReader(f)}
kind = {a: r["kind"] for a, r in areas.items()}
val = defaultdict(dict)  # (area, year) -> column -> value
status, note = {}, {}
with gzip.open(ROOT / "archive" / "faostat-pesticides.csv.gz", "rt", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    if next(reader) != HEADER:
        stop("columns changed")
    for row in reader:
        r = dict(zip(HEADER, row))
        s = SERIES.get((r["Item Code"], r["Element Code"]))
        if not s or (r["Item"], (r["Element Code"], r["Element"], r["Unit"])) != s[1:]:
            stop(f"item, element or unit changed: {r}")
        a, y = int(r["Area Code"]), int(r["Year"])
        if a not in areas or areas[a]["name"] != r["Area"]:
            stop(f"area not in scripts/areas.csv or renamed: {a} {r['Area']}")
        if r["Flag"] not in STATUS or (r["Value"] == "") != (r["Flag"] == "L"):
            stop(f"unknown flag, or a value and flag that disagree: {r}")
        v = float(r["Value"]) if r["Value"] else None
        if v is not None and v < 0:
            stop(f"negative value: {r}")
        if s[0] in val[a, y]:
            stop(f"repeated key {r['Area']} {y} {s[0]}")
        val[a, y][s[0]] = v
        if s[0] == "total":
            status[a, y], note[a, y] = STATUS[r["Flag"]], r["Note"]

total = lambda a, y: val.get((a, y), {}).get("total")
if set(val) != set(status):
    stop(f"rows without a total: {sorted(set(val) - set(status))[:5]}")
world = next(a for a in areas if kind[a] == "world")
years = sorted(y for a, y in val if a == world)
first, last = years[0], years[-1]
if years != list(range(1990, last + 1)) or last < MIN_LAST:
    stop(f"the world series has gaps or history shrank: {first} to {last}")
seen = {y for _, y in val}
if (min(seen), max(seen)) != (first, last):
    stop(f"the world covers {first}-{last} but the file covers {min(seen)}-{max(seen)}")
for c, most in (("total", 1.25), ("herbicides", 1.4), ("insecticides", 1.4), ("fungicides", 1.4), ("per_ha", 1.25)):
    s = {y: val[world, y].get(c) for y in years}
    if not all(s.values()):
        stop(f"the world has no {c} for some years")
    for y in years[1:]:
        if not 1 / most < s[y] / s[y - 1] < most:
            stop(f"implausible jump in the world's {c}: {s[y - 1]} in {y - 1}, {s[y]} in {y}")
if not 0.8 < total(world, first) / FIRST_TOTAL < 1.2:
    stop(f"implausible world total for {first}: {total(world, first)}")
for y in years:
    parts = sum(total(a, y) or 0 for a in areas if kind[a] in ("country", "former"))
    if abs(parts / total(world, y) - 1) > TOLERANCE:
        stop(f"{y}: countries add to {parts}, world is {total(world, y)}")
used = {a for a, _ in val if any(v.get("total") for k, v in val.items() if k[0] == a)}
countries = [a for a in used if kind[a] == "country"]
if len(countries) < MIN_COUNTRIES:
    stop(f"only {len(countries)} countries")


def cells(a, y):
    v = val[a, y]
    others = [v[o] for o in OTHERS if v.get(o) is not None]
    return [fmt(v["total"]), *(fmt(v.get(c)) for c in ("herbicides", "insecticides", "fungicides")),
            fmt(sum(others)) if others else "", fmt(v.get("per_ha"))]


COLS = ["total_tonnes", "herbicides_tonnes", "insecticides_tonnes", "fungicides_tonnes", "other_tonnes", "kg_per_hectare"]
order = lambda ks: sorted((a for a in used if kind[a] in ks), key=lambda a: areas[a]["name"])
span = lambda a: sorted(y for b, y in val if b == a)
repeats = lambda a, y: "" if total(a, y) is None or total(a, y - 1) is None else "yes" if total(a, y) == total(a, y - 1) else "no"
write("countries.csv", ["country", "iso3", "type", "year", *COLS, "status", "same_as_year_before", "note"],
      [[areas[a]["name"], areas[a]["iso3"], "country" if kind[a] == "country" else "former state", y, *cells(a, y), status[a, y], repeats(a, y), note[a, y]]
       for a in order(("country", "former")) for y in span(a)])
write("regions.csv", ["region", "region_type", "year", *COLS],
      [["China, total" if areas[a]["name"] == "China" else areas[a]["name"], kind[a], y, *cells(a, y)]
       for k in ("world", "continent", "subregion", "country group", "combined area") for a in order((k,)) for y in span(a)])
summary = []
for a in countries:
    ys = [y for y in span(a) if total(a, y) is not None]
    off = [y for y in ys if status[a, y] == "official"]
    summary.append([areas[a]["name"], areas[a]["iso3"], ys[-1], fmt(total(a, ys[-1])), fmt(val[a, ys[-1]].get("per_ha")), status[a, ys[-1]], repeats(a, ys[-1]),
                    off[-1] if off else "", fmt(total(a, off[-1])) if off else "", ys[0], fmt(total(a, ys[0]))])
summary.sort(key=lambda r: (-float(r[3]), r[0]))
write("summary.csv", ["country", "iso3", "latest_year", "latest_tonnes", "latest_kg_per_hectare", "latest_status", "same_as_year_before",
                      "last_official_year", "last_official_tonnes", "first_year", "first_tonnes"], summary)
print(f"{first}-{last}, {len(countries)} countries and territories, world {total(world, last):,.0f} tonnes in {last}")
