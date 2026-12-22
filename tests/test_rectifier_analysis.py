import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rectifier_analysis import analyze


class RectifierTests(unittest.TestCase):
    def test_full_wave_mean_exceeds_half_wave_mean(self):
        result = analyze(5, 50, 200)
        self.assertGreater(result["full_wave"]["mean_voltage"], result["half_wave"]["mean_voltage"])

    def test_both_rms_outputs_are_positive_and_bounded(self):
        result = analyze(5, 50, 200)
        for metrics in result.values():
            self.assertGreater(metrics["rms_voltage"], 0)
            self.assertLessEqual(metrics["rms_voltage"], 5)

    def test_invalid_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            analyze(0, 50, 200)
        with self.assertRaises(ValueError):
            analyze(5, 50, 3)


if __name__ == "__main__":
    unittest.main()
