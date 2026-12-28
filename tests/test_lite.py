import subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import vat_quick_calc
class TestVATLite(unittest.TestCase):
    def test_help_and_calc(self) -> None:
        self.assertEqual(subprocess.run([sys.executable, str(ROOT / "vat_quick_calc.py"), "--help"], capture_output=True).returncode, 0)
        o, i = vat_quick_calc.calc(ROOT / "samples" / "sample_vat_gst_ledger.csv")
        self.assertGreater(float(o - i), 500.0)
if __name__ == "__main__": unittest.main()
