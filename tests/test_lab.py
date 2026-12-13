import unittest
from src.lab import run, behavior_alerts, flow_summary, failed_logons


class LabTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(len(run()['behavior_alerts']), 2)
        self.assertEqual(behavior_alerts([], [{'process':'new','connected':False}]), [])

    def test_flow(self):
        self.assertEqual(run()['network_flows'][0]['a_to_b_bytes'], 200)
        self.assertEqual(run()['network_flows'][0]['b_to_a_bytes'], 350)
        self.assertEqual(flow_summary([]), [])

    def test_logons(self):
        self.assertEqual(run()['failed_logons'], {'demo-user': 2})
        self.assertEqual(failed_logons([]), {})

    def test_decoy(self):
        self.assertTrue(run()['decoy_integrity']['content_changed'])


if __name__ == '__main__':
    unittest.main()
