import tempfile
import unittest
from pathlib import Path
from mfy import search


class SearchTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "a.md").write_text("---\nsecret: x\n---\nТести\nТести реліз\n", encoding="utf8")

    def test_ranking(self):
        self.assertEqual(search(self.root, "ТЕСТИ реліз", 1),
                         [dict(source="a.md", line=5, score=2, text="Тести реліз")])

    def test_hidden_and_metadata(self):
        (self.root / ".private.md").write_text("secret")
        self.assertEqual(search(self.root, "secret"), [])

    def test_link(self):
        (self.root / "b.md").symlink_to(self.root / "a.md")
        self.assertEqual(len(search(self.root, "тести")), 2)

    def test_invalid(self):
        for query, limit in [("!", 1), ("test", 0), ("test", 51)]:
            with self.assertRaises(ValueError):
                search(self.root, query, limit)

    def test_ties(self):
        (self.root / "b.md").write_text("Тести", encoding="utf8")
        self.assertEqual([r["line"] for r in search(self.root, "тести")], [4, 5, 1])
