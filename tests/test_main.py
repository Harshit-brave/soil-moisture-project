import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from main import average, load_readings


class TestMain(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([40, 50, 60]), 50)

    def test_load_readings_skips_bad_values(self):
        path = os.path.join(os.path.dirname(__file__), "..", "data", "input", "soil_moisture.csv")
        valid, skipped = load_readings(path, 0, 100)
        self.assertEqual(len(valid), 6)
        self.assertEqual(skipped, 2)


if __name__ == "__main__":
    unittest.main()
