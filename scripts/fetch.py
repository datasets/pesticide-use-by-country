"""Download FAO's pesticide use file and keep the rows this dataset uses.
    python3 scripts/fetch.py        (standard library only)

archive/faostat-pesticides.csv.gz holds the rows for total pesticides and the main types in tonnes, and for the
total per hectare of cropland, unchanged. The rows for individual chemical families, and per person and per value
of production, are left out. archive/sources.json records the download's address, size, checksum and date.
"""
import csv, datetime, gzip, hashlib, io, json, pathlib, time, urllib.request, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://bulks-faostat.fao.org/production/Inputs_Pesticides_Use_E_All_Data_(Normalized).zip"
KEEP = {("1357", "5159")} | {(item, "5157") for item in ("1357", "1320", "1309", "1331", "1341", "1345", "1355")}

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=180) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
with zipfile.ZipFile(io.BytesIO(body)) as z:
    names = [n for n in z.namelist() if n.endswith("(Normalized).csv")]
    if len(names) != 1:
        raise SystemExit(f"fetch: expected one data file in the zip, found {names}")
    info = z.getinfo(names[0])
    reader = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding="utf-8-sig", newline=""))
    head = next(reader)
    i, e = head.index("Item Code"), head.index("Element Code")
    rows = [r for r in reader if (r[i], r[e]) in KEEP]
if {(r[i], r[e]) for r in rows} != KEEP:
    raise SystemExit("fetch: some item or element codes are gone")
# mtime=0 so the same rows always give the same file
with open(ROOT / "archive" / "faostat-pesticides.csv.gz", "wb") as raw, gzip.GzipFile("", "wb", 9, raw, mtime=0) as gz, \
        io.TextIOWrapper(gz, encoding="utf-8", newline="") as out:
    csv.writer(out, lineterminator="\n").writerows([head, *rows])
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "faostat-pesticides.csv.gz", "url": URL, "zipBytes": len(body), "zipSha256": hashlib.sha256(body).hexdigest(),
                   "fileDate": "%04d-%02d-%02d" % info.date_time[:3], "rowsKept": len(rows)}]}
(ROOT / "archive" / "sources.json").write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")
print(f"kept {len(rows)} rows from a file dated {meta['files'][0]['fileDate']}")
