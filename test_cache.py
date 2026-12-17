import unittest
from algorithms import simulate, POLICIES
from app import app, parse_pages, EXAMPLE


class CacheTests(unittest.TestCase):
    def test_belady(self):
        pages = parse_pages(EXAMPLE)
        self.assertEqual(simulate(pages, 3, "FIFO")["misses"], 9)
        self.assertEqual(simulate(pages, 4, "FIFO")["misses"], 10)

    def test_hit_changes_lru_only_compared_with_fifo(self):
        pages = [1, 2, 1, 3]
        self.assertEqual(simulate(pages, 2, "FIFO")["steps"][-1]["evicted"], 1)
        self.assertEqual(simulate(pages, 2, "LRU")["steps"][-1]["evicted"], 2)

    def test_frequency_beats_recency(self):
        steps = simulate([1, 1, 2, 3], 2, "LFU")["steps"]
        self.assertEqual(steps[-1]["evicted"], 2)

    def test_frequency_tie(self):
        steps = simulate([1, 2, 2, 1, 3], 2, "LFU")["steps"]
        self.assertEqual(steps[-1]["evicted"], 2)

    def test_single_slot(self):
        for policy in POLICIES:
            result = simulate([0, 0, 1], 1, policy)
            self.assertEqual(result["rate"], 33.3)
            self.assertEqual(result["steps"][0]["slots"], [0])

    def test_invalid_inputs(self):
        for raw in ["", "-1", "x", "1000", "1 " * 101]:
            with self.assertRaises(ValueError):
                parse_pages(raw)
        with self.assertRaises(ValueError):
            simulate([1], 0, "FIFO")

    def test_web_form(self):
        client = app.test_client()
        self.assertIn(b"50.0%", client.get("/?pages=1,1").data)
        self.assertIn(b"role=\"alert\"", client.get("/?size=0").data)
