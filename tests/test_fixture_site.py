"""The fixture sites must keep showing their planted problems to the shared scripts.

If a script change stops detecting a planted problem, or a fixture edit removes
one, these tests fail. Ground truth: evals/fixtures/<name>/EXPECTED.md.

Run from the repo root:  python3 -m unittest discover tests
"""
import http.server
import sys
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared" / "scripts"))
sys.path.insert(0, str(ROOT / "evals"))
import check_ai_access as cac  # noqa: E402
import scan_site  # noqa: E402
import serve_fixture  # noqa: E402


class OaklinePlumbingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        site_dir, config = serve_fixture.load_fixture("oakline-plumbing")
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), serve_fixture.make_handler(site_dir, config))
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}/"
        cls.access = cac.run(cls.url, timeout=5, delay=0)
        cls.scan = scan_site.run(cls.url, max_pages=10, timeout=5, delay=0)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def bot(self, token):
        return next(b for b in self.access["bots"] if b["token"] == token)

    def test_p1_firewall_blocks_ai_search_bots(self):
        self.assertEqual(self.access["pattern"]["code"], "ai_specific_block_likely")
        for token in ("Claude-SearchBot", "PerplexityBot"):
            self.assertTrue(self.bot(token)["key_finding"], token)
        for token in ("Googlebot", "bingbot"):
            self.assertTrue(all(l["result"] == "ok" for l in self.bot(token)["live"]), token)

    def test_p2_robots_blocks_chatgpt_search_from_services(self):
        rules = {r["page"]: r for r in self.bot("OAI-SearchBot")["robots"]}
        self.assertTrue(rules["homepage"]["allowed"])
        self.assertIn("/services/", self.access["pages"][1]["url"])
        self.assertFalse(rules["inner page"]["allowed"])

    def test_n1_gptbot_training_block_is_robots_only(self):
        self.assertFalse(self.bot("GPTBot")["robots"][0]["allowed"])
        self.assertFalse(self.bot("GPTBot")["key_finding"])

    def test_n2_no_llms_txt(self):
        self.assertFalse(self.access["llms_txt"]["present"])

    def test_p3_name_differs_in_structured_data(self):
        self.assertIn("Oakline Plumbing & Drain Co.", self.scan["consistency"]["business_names_in_structured_data"])

    def test_p4_two_phone_numbers(self):
        phones = set(self.scan["consistency"]["phones"])
        self.assertEqual(len(phones), 2, phones)

    def test_p5_booking_link_broken(self):
        booking = {b["url"].rstrip("/").rsplit("/", 1)[-1]: b for b in self.scan["booking_links"]}
        self.assertEqual(booking["book-online"]["result"], "broken")
        self.assertEqual(booking["book-online"]["status"], 404)


if __name__ == "__main__":
    unittest.main()
