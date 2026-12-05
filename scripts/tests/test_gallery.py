"""Keep the embedded gallery artwork and notices in sync with the shipped crates."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
SETS = {"heroicon": "oxblade-heroicons", "lucide": "oxblade-lucide"}


class GalleryTests(unittest.TestCase):
    def setUp(self):
        self.gallery = (ROOT / "docs/gallery.md").read_text(encoding="utf-8")

    def test_gallery_uses_the_shipped_artwork(self):
        cards = re.findall(
            r'<li class="icon-card">.*?(<svg\b.*?</svg>).*?'
            r'<code class="icon-card__name">([a-z0-9-]+)</code>.*?</li>',
            self.gallery,
            re.DOTALL,
        )
        self.assertEqual(len(cards), len(re.findall(r"<svg\b", self.gallery)))
        self.assertEqual(len(cards), len({name for _, name in cards}))
        styles = set()
        for svg, name in cards:
            prefix, _, key = name.partition("-")
            styles.add(prefix if prefix == "lucide" else key.partition("-")[0])
            path = ROOT / "crates" / SETS[prefix] / "svg" / (key + ".svg")
            pinned = path.read_text(encoding="utf-8")
            self.assertEqual(svg, "".join(line.strip() for line in pinned.splitlines()), name)
        self.assertEqual(styles, {"o", "s", "m", "c", "lucide"})

    def test_gallery_keeps_complete_upstream_notices(self):
        notices = re.findall(r"^```text\n(.*?)\n```$", self.gallery, re.DOTALL | re.MULTILINE)
        for crate in SETS.values():
            path = ROOT / "crates" / crate / "NOTICE"
            self.assertIn(path.read_text(encoding="utf-8").rstrip("\n"), notices)
