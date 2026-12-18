import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from http.server import HTTPServer
from martial_arts_log.core import analyze, chart_svg, demo_input, extreme_input
from martial_arts_log.server import Handler
from martial_arts_log.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_deterministic(self):
        a, b = analyze(demo_input()), analyze(demo_input())
        self.assertEqual(a, b)
        self.assertEqual(len(a["metrics"]), 4)
        self.assertTrue(a["rows"])
        self.assertEqual(len(a["hero"]["values"]), len(a["rows"]))
        self.assertTrue(a["notes"])

    def test_extreme_clamped(self):
        r = analyze(extreme_input())
        self.assertTrue(r["rows"])
        self.assertTrue(all(v >= 0 for v in r["hero"]["values"]))

    def test_grafico_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("#22d3ee", chart_svg())

class TestServer(unittest.TestCase):
    def test_health_demo_post(self):
        srv = HTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True); th.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1758", "porta": 17580})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(len(json.load(r)["metrics"]), 4)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/log",
                data=json.dumps({"style": "karate", "sessions_per_week": 3, "minutes": 75, "belt_level": 2, "sparring_pct": 15}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as r:
                self.assertTrue(json.load(r)["rows"])
        finally:
            srv.shutdown()

class TestTrilingual(unittest.TestCase):
    def test_i18n_keys_equal(self):
        start = PAGE.index("const I18N = ") + len("const I18N = ")
        end = PAGE.index(";\n", start)
        i18n = json.loads(PAGE[start:end])
        en = sorted(i18n["en"])
        self.assertGreaterEqual(len(en), 30)
        self.assertEqual(sorted(i18n["pt"]), en)
        self.assertEqual(sorted(i18n["es"]), en)
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "#22d3ee"):
            self.assertIn(needle, PAGE)

    def test_readmes_cross_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)


class TestMartialArts(unittest.TestCase):
    def test_blocks_sum_to_session(self):
        r = analyze({"style": "capoeira", "sessions_per_week": 2, "minutes": 90,
                     "belt_level": 3, "sparring_pct": 20})
        blocks = [row for row in r["rows"] if row["k"].startswith("blk_")]
        self.assertEqual(sum(int(row["v"].split()[0]) for row in blocks), 90)
        self.assertTrue(any(row["k"] == "tech_ginga" for row in r["rows"]))

    def test_beginner_sparring_capped(self):
        r = analyze({"style": "karate", "sessions_per_week": 3, "minutes": 60,
                     "belt_level": 1, "sparring_pct": 60})
        sparring = [row for row in r["rows"] if row["k"] == "blk_sparring"]
        self.assertTrue(sparring and int(sparring[0]["v"].split()[0]) <= 6)
        self.assertIn("note_sparring_cap", r["notes"])

if __name__ == "__main__":
    unittest.main()
