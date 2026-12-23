import tempfile
import os
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

class TestDashboard(unittest.TestCase):
    def test_demo_and_private(self):
        with tempfile.TemporaryDirectory() as temp:
            old=os.environ.get("AI_SALES_DATA_DIR")
            os.environ["AI_SALES_DATA_DIR"]=temp
            try:
                at=AppTest.from_file(str(Path(__file__).with_name("app.py")),default_timeout=20).run()
                self.assertFalse(at.exception)
                self.assertEqual(at.metric[0].value,"4")
                at.text_input[0].set_value("Synthetic test customer")
                at.text_input[1].set_value("Automation")
                at.number_input[0].set_value(60000)
                at.selectbox[0].set_value("High")
                at.button[0].click().run()
                self.assertFalse(at.exception)
                self.assertEqual(at.metric[0].value,"5")
                self.assertIn("Hot Lead",at.success[0].value)
                at.radio[0].set_value("Private leads").run()
                self.assertFalse(at.exception)
                self.assertEqual(at.metric[0].value,"0")
                self.assertEqual(at.text_input[0].value,"")
                at.button[0].click().run()
                self.assertTrue(at.error)
                self.assertEqual(at.metric[0].value,"0")
            finally:
                if old is None: os.environ.pop("AI_SALES_DATA_DIR",None)
                else: os.environ["AI_SALES_DATA_DIR"]=old

if __name__=="__main__": unittest.main()
