"""Tests for skills/ai-content-plan/scripts/gsc_summary.py on a fictional Search Console export.

Run from the repo root:  python3 -m unittest discover tests
"""
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "ai-content-plan" / "scripts"))
import gsc_summary  # noqa: E402

EXPORT = ROOT / "evals" / "fixtures" / "oakline-plumbing" / "search-console"


def texts(rows):
    return [r["text"] for r in rows]


class FolderTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = gsc_summary.summarize(EXPORT, brands=["oakline"])

    def test_reads_filters_and_counts(self):
        self.assertEqual(self.s["filters"]["Date"], "Last 3 months")
        self.assertEqual(self.s["query_rows"], 20)
        self.assertEqual(self.s["page_rows"], 5)

    def test_branded_share_and_exclusion(self):
        self.assertEqual(self.s["branded_share"]["queries"], 2)
        self.assertNotIn("oakline plumbing", texts(self.s["top_queries"]))

    def test_almost_there_window(self):
        almost = texts(self.s["almost_there"])
        self.assertIn("water heater repair riverside", almost)   # position 18.3
        self.assertIn("drain cleaning riverside", almost)        # position 6.8
        self.assertNotIn("leak detection riverside", almost)     # position 22.5
        self.assertNotIn("emergency plumber riverside", almost)  # position 4.1
        self.assertEqual(almost[0], "plumber riverside")         # sorted by impressions

    def test_questions_and_prices(self):
        q = texts(self.s["questions"])
        self.assertIn("water heater leaking what to do", q)
        self.assertIn("why does my drain keep clogging", q)
        self.assertNotIn("plumber riverside", q)
        self.assertEqual(texts(self.s["price_questions"]),
                         ["how much does drain cleaning cost", "water heater replacement cost"])

    def test_percent_and_numbers_parsed(self):
        row = next(r for r in self.s["top_queries"] if r["text"] == "drain cleaning riverside")
        self.assertEqual((row["clicks"], row["impressions"], row["ctr"], row["position"]), (9, 377, 2.39, 6.8))

    def test_no_row_limit_note_for_small_export(self):
        self.assertFalse(any("row limit" in n for n in self.s["notes"]))

    def test_render(self):
        out = gsc_summary.render(self.s)
        self.assertIn("Almost there", out)
        self.assertIn("Last 3 months", out)


class SourcesTest(unittest.TestCase):
    def test_zip_and_single_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            z = Path(tmp) / "export.zip"
            with zipfile.ZipFile(z, "w") as zf:
                for p in EXPORT.glob("*.csv"):
                    zf.write(p, f"site-Performance-on-Search/{p.name}")
            self.assertEqual(gsc_summary.summarize(z)["query_rows"], 20)
        self.assertEqual(gsc_summary.summarize(EXPORT / "Queries.csv")["page_rows"], 5)

    def test_row_limit_noted(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = "".join(f"query {i},0,10,0%,30\n" for i in range(1000))
            (Path(tmp) / "Queries.csv").write_text("Top queries,Clicks,Impressions,CTR,Position\n" + rows)
            s = gsc_summary.summarize(tmp)
            self.assertTrue(any("1000-row limit" in n for n in s["notes"]))
            self.assertTrue(any("--brand" in n for n in s["notes"]))

    def test_missing_queries_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit):
                gsc_summary.summarize(tmp)


if __name__ == "__main__":
    unittest.main()
