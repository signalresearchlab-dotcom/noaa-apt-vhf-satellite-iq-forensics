import unittest
from scripts.noaa_apt_forensics_engine import synthesize_and_verify_apt_pipeline

class TestNoaaAptForensics(unittest.TestCase):
    def test_doppler_and_dual_sync_ab_lock(self):
        rep = synthesize_and_verify_apt_pipeline()
        self.assertAlmostEqual(rep["estimated_doppler_slope_hz_s"], -19.52, delta=0.5)
        self.assertGreaterEqual(rep["dual_sync_ab_correlation_r"], 0.95)

if __name__ == "__main__":
    unittest.main()
