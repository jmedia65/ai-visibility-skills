#!/usr/bin/env python3
"""Summarize a Google Search Console Performance export for content planning.

In Search Console, open Performance, click EXPORT, choose "Download CSV" and
pass this script the downloaded zip, the unpacked folder, or the files
themselves. It reads three files and ignores the rest:

  Queries.csv   Top queries, Clicks, Impressions, CTR, Position
  Pages.csv     Top pages, Clicks, Impressions, CTR, Position
  Filters.csv   the date range and search type of the export

    python3 gsc_summary.py <zip | folder | Queries.csv> [--brand NAME ...] [--json out.json]

Standard library only. All sums cover the exported rows only: Search Console
exports at most 1,000 rows per table and leaves out rare and anonymized queries.
"""
import argparse
import csv
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROW_LIMIT = 1000
QUESTION_RE = re.compile(r"\b(how|what|why|when|where|who|which)\b|^(can|do|does|is|are|should|will)\b|\?", re.I)
PRICE_RE = re.compile(r"\b(cost|costs|price|prices|pricing|how much|fee|fees|cheap|affordable|rates?)\b", re.I)

# Heuristic thresholds, reported in the output so nobody mistakes them for Google's.
ALMOST_MIN_POS, ALMOST_MAX_POS = 5.0, 20.0
LOW_CTR_MAX_POS, LOW_CTR_BELOW = 5.0, 2.0


def _number(value):
    value = (value or "").strip().replace(",", "")
    if value.endswith("%"):
        value = value[:-1]
    try:
        return float(value)
    except ValueError:
        return 0.0


def _read_tables(source):
    """Return {'queries': text, 'pages': text, 'filters': text} from a zip, folder or file."""
    source = Path(source)
    found = {}

    def take(name, text):
        low = name.lower()
        for key in ("queries", "pages", "filters"):
            if low.endswith(f"{key}.csv"):
                found.setdefault(key, text)

    if source.is_file() and zipfile.is_zipfile(source):
        with zipfile.ZipFile(source) as z:
            for name in z.namelist():
                take(Path(name).name, z.read(name).decode("utf-8-sig"))
    elif source.is_dir():
        for p in source.iterdir():
            if p.suffix.lower() == ".csv":
                take(p.name, p.read_text(encoding="utf-8-sig"))
    elif source.is_file():
        take(source.name, source.read_text(encoding="utf-8-sig"))
        for p in source.parent.glob("*.csv"):  # the export's other files sit next to it
            take(p.name, p.read_text(encoding="utf-8-sig"))
    return found


def _rows(text):
    reader = csv.reader(io.StringIO(text))
    header = next(reader, [])
    if len(header) < 5:
        return []
    rows = []
    for r in reader:
        if len(r) < 5 or not r[0].strip():
            continue
        rows.append({"text": r[0].strip(), "clicks": int(_number(r[1])), "impressions": int(_number(r[2])),
                     "ctr": round(_number(r[3]), 2), "position": round(_number(r[4]), 1)})
    return rows


def _filters(text):
    out = {}
    for r in csv.reader(io.StringIO(text or "")):
        if len(r) >= 2 and r[0] != "Filter":
            out[r[0].strip()] = r[1].strip()
    return out


def summarize(source, brands=(), top=25):
    tables = _read_tables(source)
    if "queries" not in tables:
        raise SystemExit(f"No Queries.csv found in {source}. Export Performance as CSV from Search Console.")
    queries = _rows(tables["queries"])
    pages = _rows(tables.get("pages", ""))
    brand_re = re.compile("|".join(re.escape(b.lower()) for b in brands if b.strip())) if brands else None

    def branded(q):
        return bool(brand_re and brand_re.search(q["text"].lower()))

    by_impr = lambda rows: sorted(rows, key=lambda r: (-r["impressions"], r["position"]))
    nonbrand = [q for q in queries if not branded(q)]
    total_impr = sum(q["impressions"] for q in queries) or 1
    total_clicks = sum(q["clicks"] for q in queries) or 1
    brand_rows = [q for q in queries if branded(q)]

    notes = ["Sums cover the exported rows only. Search Console leaves out rare and anonymized queries."]
    if len(queries) >= ROW_LIMIT:
        notes.append(f"The export hit Search Console's {ROW_LIMIT}-row limit, so less common queries are missing. "
                     "Exporting a shorter date range or filtering by page can show more.")
    if not brands:
        notes.append("No --brand given, so searches for the business's own name are mixed in with the rest.")

    return {
        "source": str(source),
        "filters": _filters(tables.get("filters")),
        "query_rows": len(queries),
        "page_rows": len(pages),
        "totals_exported": {"clicks": sum(q["clicks"] for q in queries),
                            "impressions": sum(q["impressions"] for q in queries)},
        "brand_terms": list(brands),
        "branded_share": {
            "impressions_pct": round(100 * sum(q["impressions"] for q in brand_rows) / total_impr, 1),
            "clicks_pct": round(100 * sum(q["clicks"] for q in brand_rows) / total_clicks, 1),
            "queries": len(brand_rows),
        } if brands else None,
        "thresholds": {
            "almost_there_position": [ALMOST_MIN_POS, ALMOST_MAX_POS],
            "low_ctr": f"position <= {LOW_CTR_MAX_POS} and CTR below {LOW_CTR_BELOW}%",
            "note": "Rules of thumb for sorting, not Google thresholds.",
        },
        "top_queries": by_impr(nonbrand)[:top],
        "almost_there": by_impr([q for q in nonbrand
                                 if ALMOST_MIN_POS <= q["position"] <= ALMOST_MAX_POS])[:top],
        "low_ctr": by_impr([q for q in nonbrand
                            if q["position"] <= LOW_CTR_MAX_POS and q["ctr"] < LOW_CTR_BELOW and q["impressions"] >= 20])[:top],
        "questions": by_impr([q for q in nonbrand if QUESTION_RE.search(q["text"])])[:top],
        "price_questions": by_impr([q for q in nonbrand if PRICE_RE.search(q["text"])])[:top],
        "top_pages": by_impr(pages)[:top],
        "notes": notes,
    }


def render(s):
    def table(rows, label):
        out = [f"\n{label} ({len(rows)})"]
        for r in rows:
            out.append(f"  {r['impressions']:>7} impr  {r['clicks']:>5} clicks  {r['ctr']:>6.2f}%  pos {r['position']:>5.1f}  {r['text']}")
        return out if rows else [f"\n{label}: none"]

    f = s["filters"]
    lines = [f"Search Console export: {s['source']}",
             f"Period: {f.get('Date', 'not stated')} · Search type: {f.get('Search type', 'not stated')}",
             f"Rows: {s['query_rows']} queries, {s['page_rows']} pages · Exported totals: "
             f"{s['totals_exported']['clicks']} clicks, {s['totals_exported']['impressions']} impressions"]
    if s["branded_share"]:
        b = s["branded_share"]
        lines.append(f"Searches including {', '.join(s['brand_terms'])}: {b['impressions_pct']}% of impressions, "
                     f"{b['clicks_pct']}% of clicks ({b['queries']} queries)")
    lines += table(s["top_queries"], "Top searches (not the business name)")
    lines += table(s["almost_there"], f"Almost there: position {ALMOST_MIN_POS:g}-{ALMOST_MAX_POS:g}")
    lines += table(s["low_ctr"], "Seen high up but rarely clicked")
    lines += table(s["questions"], "Question searches")
    lines += table(s["price_questions"], "Price searches")
    lines += table(s["top_pages"], "Top pages")
    lines.append("")
    lines += [f"Note: {n}" for n in s["notes"]]
    lines.append(f"Note: {s['thresholds']['note']}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Summarize a Search Console Performance export (CSV) for content planning.")
    ap.add_argument("source", help="the exported zip, the unpacked folder, or Queries.csv")
    ap.add_argument("--brand", action="append", default=[], help="a word from the business's name (repeatable)")
    ap.add_argument("--top", type=int, default=25, help="rows per list (default 25)")
    ap.add_argument("--json", help="also write the full summary to this JSON file")
    args = ap.parse_args(argv)
    s = summarize(args.source, args.brand, args.top)
    print(render(s))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(s, fh, indent=2)
        print(f"\nFull summary written to {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
