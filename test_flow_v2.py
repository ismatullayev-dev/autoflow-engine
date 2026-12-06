import unittest
from flow_engine import execute

class FlowTests(unittest.TestCase):
    def test_pipeline(self):
        result,history = execute(" A\nA ",[{"type":"strip"},{"type":"lowercase"},{"type":"unique_lines"}])
        self.assertEqual(result,"a")
        self.assertEqual(len(history),3)
    def test_unknown(self):
        with self.assertRaisesRegex(ValueError,"Step 1"):
            execute("text",[{"type":"invalid"}])
