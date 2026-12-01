import tempfile
import unittest
from pathlib import Path
from file_index import search_files


class SearchTests(unittest.TestCase):
    def test_search(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes").mkdir()
            (root / "notes" / "Report.txt").touch()
            (root / "photo.jpg").touch()
            self.assertEqual(search_files(root, "REPORT"), ["notes/Report.txt"])
            self.assertEqual(search_files(root, "missing"), [])
            with self.assertRaises(ValueError):
                search_files(root, " ")


if __name__ == "__main__":
    unittest.main()
