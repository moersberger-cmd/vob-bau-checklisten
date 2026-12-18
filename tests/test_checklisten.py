import unittest
from checklisten import find_by_gewerk, get_checkliste, list_ids, load_checklisten


class TestChecklisten(unittest.TestCase):
    def test_loads_all_seven(self):
        self.assertEqual(len(load_checklisten()), 7)
        self.assertIn("druck", list_ids())
        self.assertIn("abdichtung", list_ids())

    def test_lookup_and_search(self):
        vde = get_checkliste("vde")
        self.assertIsNotNone(vde)
        self.assertIn("0100-600", vde["norm"])
        hits = find_by_gewerk("Estrich")
        self.assertTrue(len(hits) >= 1)


if __name__ == "__main__":
    unittest.main()
