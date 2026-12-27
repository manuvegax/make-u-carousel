import unittest,csv,sys
from pathlib import Path
base=Path(__file__).resolve().parents[1]/"skills"/"reverse-post"
sys.path.insert(0,str(base/"scripts"))
from compare import summarize
from inspect_pages import order
class Reverse(unittest.TestCase):
    def setUp(self):
        with (base/"examples/synthetic.csv").open(encoding="utf8") as f:self.rows=list(csv.DictReader(f))
    def test_scope(self):
        r=summarize(self.rows)
        self.assertEqual(r["excluded"],["G"])
        self.assertEqual(r["groups"][1]["ratio"],1.5)
        self.assertEqual(r["groups"][1]["low"],"C")
        self.assertEqual(r["groups"][2]["status"],"insufficient")
    def test_zero(self):
        for r in self.rows[3:]:r["saves"]="0"
        x=summarize(self.rows)["groups"][1]
        self.assertIsNone(x["ratio"])
        self.assertEqual(x["difference"],6)
    def test_duplicate(self):
        with self.assertRaises(ValueError):summarize(self.rows*2)
    def test_order(self):
        self.assertEqual(sorted([Path("10.jpg"),Path("2.jpg")],key=order)[0].stem,"2")
