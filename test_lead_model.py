import tempfile
import unittest
from pathlib import Path
from lead_model import calculate_score, records, seed_demo, add_lead, csv_export

class TestLeadModel(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(calculate_score(50000,"High","AI"),(80,"Hot Lead"))
        self.assertEqual(calculate_score(20000,"Medium","AI"),(40,"Cold Lead"))
        self.assertEqual(calculate_score(20001,"Medium","AI"),(60,"Warm Lead"))
        self.assertEqual(calculate_score(60000,"High","AI"),(90,"Hot Lead"))
        for bad in [-1,float("nan"),float("inf")]:
            with self.assertRaises(ValueError): calculate_score(bad,"High","AI")
    def test_persistence_and_isolation(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/"demo.sqlite3"; q=Path(temp)/"private.sqlite3"
            seed_demo(p); seed_demo(p)
            self.assertEqual(len(records(p)),4)
            self.assertEqual(records(q),[])
            with self.assertRaises(ValueError): add_lead(q," ","AI",1000,"Low")
            add_lead(q,"=DEMO","AI",60000,"High")
            self.assertEqual(records(q)[0]["status"],"Hot Lead")
            self.assertIn("'=DEMO",csv_export(records(q)))
            self.assertEqual(len(records(p)),4)

if __name__=="__main__": unittest.main()
