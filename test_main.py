import unittest
from main import execute
class Test(unittest.TestCase):
    def test_workflow(self):
        self.assertEqual(execute(" a ",["strip","upper"]),"A")
    def test_unknown(self):
        with self.assertRaises(ValueError): execute("a",["shell"])
