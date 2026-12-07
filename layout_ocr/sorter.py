"""Bounding-box region grouping and reading-order sorter for OCR blocks."""

from __future__ import annotations

from typing import Dict, List


class LayoutOCR:
    @staticmethod
    def sort_reading_order(blocks: List[Dict[str, object]], row_tolerance: int = 15) -> List[Dict[str, object]]:
        return sorted(blocks, key=lambda b: (int(b["y"]) // row_tolerance, int(b["x"])))
