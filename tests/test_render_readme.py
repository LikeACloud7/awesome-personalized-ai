from __future__ import annotations

import unittest
from pathlib import Path

from scripts.render_readme import build, replace_region


ROOT = Path(__file__).resolve().parents[1]


class ReadmeRendererTests(unittest.TestCase):
    def test_repository_readme_is_synchronized(self) -> None:
        readme = ROOT / "README.md"
        self.assertEqual(
            build(ROOT / "data" / "benchmarks.json", readme),
            readme.read_text(encoding="utf-8"),
        )

    def test_replacement_treats_markdown_escapes_literally(self) -> None:
        original = "before\n<!-- X:START -->old<!-- X:END -->\nafter"
        replacement = "<!-- X:START -->A \\| B<!-- X:END -->"
        self.assertIn(
            r"A \| B",
            replace_region(original, "<!-- X:START -->", "<!-- X:END -->", replacement),
        )


if __name__ == "__main__":
    unittest.main()
