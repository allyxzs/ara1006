import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from forest_guide.core import GOALS, demo, grafico_svg, guide  # noqa: E402
from forest_guide.server import Handler  # noqa: E402
from forest_guide.web import I18N, page_html  # noqa: E402


class CoreTests(unittest.TestCase):
    def test_demo_deterministic(self):
        self.assertEqual(demo(), demo())
        r = demo()["result"]
        self.assertEqual(r["density_per_ha"], 1667)
        self.assertEqual(r["seedlings_estimate"], 4401)
        self.assertEqual(r["readiness_score"], 80)
        self.assertEqual(len(r["trail"]), 9)

    def test_each_goal_has_ordered_trail(self):
        for goal in GOALS:
            r = guide({"goal": goal, "area_ha": 1.5})
            orders = [s["order"] for s in r["trail"]]
            self.assertEqual(orders, list(range(1, len(orders) + 1)))
            self.assertTrue(r["checklist"])
            self.assertEqual(len(r["seasonal_calendar"]), 4)
            self.assertEqual(r["disclaimer_id"], "educational_only")

    def test_dry_sandy_widens_spacing_and_raises_risk(self):
        wet = guide({"goal": "planting", "soil": "loam", "water": "abundant"})
        dry = guide({"goal": "planting", "soil": "sandy", "water": "dry"})
        self.assertGreater(dry["spacing_m"]["row"], wet["spacing_m"]["row"])
        self.assertLess(dry["density_per_ha"], wet["density_per_ha"])
        self.assertIn("drought_sandy", [r["id"] for r in dry["risks"]])
        self.assertLess(dry["readiness_score"], wet["readiness_score"])

    def test_steep_and_clay_risks(self):
        r = guide({"goal": "restoration", "slope_pct": 45, "canopy_pct": 5,
                   "soil": "clay", "water": "abundant"})
        ids = [x["id"] for x in r["risks"]]
        self.assertIn("erosion_steep", ids)
        self.assertIn("waterlogging_clay", ids)
        self.assertIn("exposed_soil", ids)
        self.assertIn("plant_on_contour", r["recommendations"])

    def test_pruning_only_fills_gaps(self):
        full = guide({"goal": "planting", "area_ha": 2})
        prune = guide({"goal": "pruning", "area_ha": 2, "canopy_pct": 80})
        self.assertLess(prune["seedlings_estimate"],
                        full["seedlings_estimate"])
        self.assertIn("never_top_trees", prune["recommendations"])

    def test_validation(self):
        for bad in ({"goal": "burn"}, {"soil": "mud"}, {"area_ha": 0},
                    {"slope_pct": 101}, {"area_ha": "big"}, "nope"):
            with self.assertRaises(ValueError):
                guide(bad)

    def test_grafico_deterministic(self):
        svg = grafico_svg()
        self.assertEqual(svg, grafico_svg())
        self.assertIn("1667", svg)
        self.assertIn("restoration", svg)


class I18nTests(unittest.TestCase):
    def test_same_keys_all_languages(self):
        keys = {lang: set(d) for lang, d in I18N.items()}
        self.assertEqual(set(keys), {"en", "pt", "es"})
        self.assertEqual(keys["en"], keys["pt"])
        self.assertEqual(keys["en"], keys["es"])
        for d in I18N.values():
            self.assertTrue(all(v.strip() for v in d.values()))

    def test_page_has_selector_localstorage_en_default(self):
        html = page_html()
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "localStorage", '|| "en"', '<html lang="en">'):
            self.assertIn(marker, html)
        m = re.search(r"const I18N = (\{.*?\});\nlet lang", html, re.S)
        self.assertIsNotNone(m)
        parsed = json.loads(m.group(1))
        self.assertEqual(set(parsed["en"]), set(parsed["pt"]))
        self.assertEqual(set(parsed["en"]), set(parsed["es"]))

    def test_every_core_id_is_translated(self):
        for goal in GOALS:
            r = guide({"goal": goal, "slope_pct": 45, "soil": "sandy",
                       "water": "dry", "climate": "arid", "canopy_pct": 5})
            needed = (["step_" + s["id"] for s in r["trail"]]
                      + ["check_" + c for c in r["checklist"]]
                      + ["risk_" + x["id"] for x in r["risks"]]
                      + ["rec_" + x for x in r["recommendations"]]
                      + ["season_" + c["season"] for c in r["seasonal_calendar"]]
                      + ["action_" + c["action"] for c in r["seasonal_calendar"]])
            for lang in ("en", "pt", "es"):
                for key in needed:
                    self.assertIn(key, I18N[lang], f"{lang}:{key}")

    def test_readmes_exist_and_link_each_other(self):
        names = ["README.md", "README.pt-BR.md", "README.es.md"]
        for name in names:
            path = os.path.join(ROOT, name)
            self.assertTrue(os.path.isfile(path), name)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            for other in names:
                if other != name:
                    self.assertIn(other, text, f"{name} -> {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("10060", text)


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever,
                                      daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def _get(self, path):
        with urllib.request.urlopen(
                f"http://127.0.0.1:{self.port}{path}", timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        status, body = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1006", "porta": 10060})

    def test_demo_and_page(self):
        _, body = self._get("/api/demo")
        self.assertEqual(json.loads(body)["result"]["goal"], "restoration")
        _, html = self._get("/")
        self.assertIn("Forest Guide", html)

    def test_post_guide_and_error(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/guide",
            data=json.dumps({"goal": "pruning", "area_ha": 1}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as r:
            self.assertEqual(json.loads(r.read())["goal"], "pruning")
        bad = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/guide",
            data=b'{"goal":"burn"}',
            headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad, timeout=5)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
