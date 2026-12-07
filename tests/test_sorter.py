import unittest
from layout_ocr import LayoutOCR


class TestLayoutOCR(unittest.TestCase):
    def test_sort_reading_order(self):
        blocks = [{"x": 200, "y": 10, "text": "B"}, {"x": 10, "y": 12, "text": "A"}]
        ordered = LayoutOCR.sort_reading_order(blocks)
        self.assertEqual([b["text"] for b in ordered], ["A", "B"])


if __name__ == "__main__":
    unittest.main()
