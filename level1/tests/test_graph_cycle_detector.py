from unittest import TestCase
from level1.py_graph_cycle_detector import py_graph_cycle_detector

class TestGraphCycleDetector(TestCase):
    def test_graph_cycle_detector(self) -> None:
        print(self.assertTrue(py_graph_cycle_detector({0: [1], 1: [2], 2: [0]})))  # Expected: True
        print(self.assertFalse(py_graph_cycle_detector({0: [1], 1: [2], 2: []})))  # Expected: False
        print(self.assertFalse(py_graph_cycle_detector({})))  # Expected: False
