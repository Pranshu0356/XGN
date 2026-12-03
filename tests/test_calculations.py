import sys, os, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from calculations import calculate, convenience_fee, inr, ValidationError
DG = "Stand Alone DG Set"
class T(unittest.TestCase):
    def test_slabs(self):
        for k, f in [(100,0),(249,0),(250,1000),(500,1000),(501,2000),(1000,2000),(1001,5000)]:
            self.assertEqual(convenience_fee(k), f)
    def test_cte(self):
        self.assertEqual(calculate(DG,"CTE",300,["Water","Air"])["total"], 4000)
        self.assertEqual(calculate(DG,"CTE",300,["Water"])["air"], 0)
    def test_cto(self):
        r = calculate(DG,"CTO",600,["Air"],3); self.assertEqual((r["air"], r["water"], r["total"]), (6000,0,6000))
        self.assertEqual(calculate(DG,"CTO",2000,["Water","Air"],2)["total"], 20000)
    def test_invalid(self):
        for args in [(DG,"CTE",0,["Air"]),(DG,"CTE",-5,["Air"]),(DG,"CTE","",["Air"]),(DG,"CTE",300,[]),
                     (DG,"CTO",300,["Air"],0),(DG,"CTO",300,["Air"],-1),(DG,"CTO",300,["Air"],1.5),(DG,"CTO",300,["Air"],""),
                     ("Mining Project Activity","CTE",300,["Air"])]:
            with self.assertRaises(ValidationError): calculate(*args)
    def test_inr(self): self.assertEqual(inr(100000), "₹1,00,000"); self.assertEqual(inr(5000), "₹5,000")
if __name__ == "__main__": unittest.main()
