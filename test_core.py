# Created and owned by Shoukhin.
import unittest
from pathlib import Path
import core
P=Path(__file__).parent
class Tests(unittest.TestCase):
    def setUp(self):self.table=core.load(P/"example-routes.json")
    def test_route(self):self.assertEqual(core.call_policy(self.table,"status",{})["tool"],"demo_status")
    def test_hidden_paths(self):self.assertNotIn("script",core.routes(self.table)["routes"][0])
    def test_unknown(self):
        with self.assertRaises(ValueError):core.call_policy(self.table,"other",{})
    def test_bad_args(self):
        with self.assertRaises(ValueError):core.call_policy(self.table,"status",[])
    def test_limit(self):
        with self.assertRaises(ValueError):core.call_policy(self.table,"status",{"a":"x"*70000})
    def test_result_limit(self):
        with self.assertRaises(ValueError):core.bounded_result({"a":"x"*300000})
    def test_duplicate(self):
        d={"alias":"x","script":"fixture_server.py","tool":"demo_status"}
        with self.assertRaises(ValueError):core.validate({"routes":[d,d]},P)
    def test_unknown_config_field(self):
        with self.assertRaises(ValueError):core.validate({"routes":[{"alias":"a","script":"fixture_server.py","tool":"demo_status","shell":"other"}]},P)
