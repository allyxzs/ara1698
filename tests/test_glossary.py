
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from glossary_trilingual.core import analyze, chart, demo
from glossary_trilingual.server import handle
from glossary_trilingual.web import PAGE

class TestGlossary(unittest.TestCase):
    def test_demo_complete(self):
        d = demo(); self.assertEqual(d["total"], 5); self.assertEqual(d["complete_terms"], 5)
        self.assertEqual(d["average_score"], 100.0)
    def test_partial_term_score(self):
        d = analyze([{"field": "Physics", "en": "mass", "pt": "massa",
                      "definition_en": "amount of matter"}])
        self.assertEqual(d["items"][0]["score"], 50)
        self.assertEqual(d["items"][0]["languages_present"], 2)
    def test_query_accent_insensitive(self):
        d = analyze({"query": "fotossintese"})
        self.assertEqual(d["total"], 1); self.assertEqual(d["items"][0]["en"], "photosynthesis")
        d = analyze({"query": "entropia"}); self.assertEqual(d["items"][0]["es"], "entropía")
    def test_rejects_bad(self):
        with self.assertRaises(ValueError): analyze([])
        with self.assertRaises(ValueError): analyze([{"pt": "massa"}])
    def test_chart_deterministic(self):
        self.assertEqual(chart(), chart()); self.assertIn("entropy", chart())
    def test_trilingual_page_keys(self):
        for k in ["title","subtitle","hero","demo","run","input","result","total","average","top","search","filter","all","privacy","language","score","category","detail","open","port","empty","limit"]:
            self.assertEqual(PAGE.count(f'"{k}":'), 3, k)
        for s in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"]:
            self.assertIn(s, PAGE)
    def test_readmes_link(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        en = open(os.path.join(root, "README.md"), encoding="utf-8").read()
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
        for f in ("README.pt-BR.md", "README.es.md"):
            self.assertIn("README.md", open(os.path.join(root, f), encoding="utf-8").read())
    def test_api(self):
        code, _, body = handle("GET", "/api/health")
        self.assertEqual(code, 200); self.assertIn(b'"ok": true', body)
        self.assertEqual(handle("GET", "/api/demo")[0], 200)
        self.assertEqual(handle("POST", "/api/lookup", b"{bad")[0], 400)

if __name__ == "__main__":
    unittest.main()
