import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/library-design/scripts/catalog.py"


def run(rows, *flags):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--file", "-", *flags],
        input=json.dumps(rows), text=True, capture_output=True,
    )


class CatalogTest(unittest.TestCase):
    rows = [
        {"name": "Studio A", "url": "https://studio.example", "categories": ["photography"],
         "styles": ["Grid", "Minimal"]},
        {"name": "Café", "url": "https://cafe.example", "categories": ["food"],
         "styles": ["Grid"], "preview": None},
        {"name": "Bakery", "url": "https://bread.example", "categories": ["food"], "styles": []},
    ]

    def read(self, *flags):
        result = run(self.rows, *flags)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_inventory(self):
        data = self.read("--inventory")
        self.assertEqual(data["total"], 3)
        self.assertEqual(data["categories"], {"food": 2, "photography": 1})
        self.assertEqual(data["styles"]["Grid"], 2)

    def test_exact_matching_and_missing_preview(self):
        data = self.read("--category", "FOOD", "--style", "grid", "--query", "CAFÉ")
        self.assertEqual([r["name"] for r in data["entries"]], ["Café"])
        self.assertIsNone(data["entries"][0]["preview"])

    def test_tag_intersection_and_empty_results(self):
        data = self.read("--style", "Grid", "--style", "Minimal")
        self.assertEqual([r["name"] for r in data["entries"]], ["Studio A"])
        self.assertEqual(self.read("--category", "food", "--style", "Minimal"), {"matched": 0, "entries": []})

    def test_limit_preserves_total_and_library_order(self):
        data = self.read("--category", "food", "--limit", "1")
        self.assertEqual((data["matched"], len(data["entries"]), data["entries"][0]["name"]), (2, 1, "Café"))

    def test_schema_error(self):
        result = run({"error": "login"})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("top-level array", result.stderr)
