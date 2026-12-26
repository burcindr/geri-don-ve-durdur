# -*- coding: utf-8 -*-
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from detector import load_events
from rules import run_rules


def events(name):
    rows, skipped = load_events(ROOT / "samples" / name)
    return rows, skipped


class DetectorTests(unittest.TestCase):
    def test_attack_log_raises_the_main_rules(self):
        attack, _ = events("attack.log")
        baseline, _ = events("baseline.log")
        alerts = run_rules(attack, baseline, "v2")
        names = {item["rule"] for item in alerts}
        self.assertIn("RULE-FAIL-BURST", names)
        self.assertIn("RULE-FAIL-THEN-SUCCESS", names)
        self.assertIn("RULE-NEW-SOURCE", names)
        self.assertIn("RULE-ODD-HOUR", names)
        self.assertIn("RULE-DORMANT", names)
        for item in alerts:
            for key in ("timestamp", "source", "rule", "attack_id", "severity", "evidence"):
                self.assertIn(key, item)

    def test_benign_log_stays_quiet(self):
        benign, _ = events("benign.log")
        baseline, _ = events("baseline.log")
        alerts = run_rules(benign, baseline, "v2")
        self.assertEqual(alerts, [])

    def test_slow_attempts_bypass_v1_and_v2_catches_them(self):
        slow, _ = events("evasion_slow.log")
        baseline, _ = events("baseline.log")
        v1 = {item["rule"] for item in run_rules(slow, baseline, "v1")}
        v2 = {item["rule"] for item in run_rules(slow, baseline, "v2")}
        self.assertNotIn("RULE-FAIL-BURST", v1)
        self.assertNotIn("RULE-FAIL-THEN-SUCCESS", v1)
        self.assertIn("RULE-SLOW-BURST", v2)
        self.assertIn("RULE-FAIL-THEN-SUCCESS", v2)

    def test_bad_lines_are_skipped(self):
        path = ROOT / "samples" / "_bad.log"
        path.write_text("not a login line\n", encoding="utf-8")
        try:
            rows, skipped = load_events(path)
        finally:
            path.unlink()
        self.assertEqual(rows, [])
        self.assertEqual(skipped, 1)

    def test_cli_writes_json(self):
        output = ROOT / "evidence" / "_test_alerts.json"
        command = [
            sys.executable,
            str(ROOT / "detector.py"),
            "--input",
            str(ROOT / "samples" / "attack.log"),
            "--baseline",
            str(ROOT / "samples" / "baseline.log"),
            "--output",
            str(output),
        ]
        completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(output.read_text(encoding="utf-8"))
        self.assertGreaterEqual(payload["alert_count"], 4)
        output.unlink()

    def test_split_sources_are_caught_after_the_patch(self):
        rows, _ = events("atlatma_iki_ip.log")
        baseline, _ = events("baseline.log")
        names = {item["rule"] for item in run_rules(rows, baseline, "v2")}
        self.assertIn("RULE-SPLIT-SOURCE", names)

    def test_rotated_sources_are_caught(self):
        rows, _ = events("atlatma_rotate.log")
        baseline, _ = events("baseline.log")
        names = {item["rule"] for item in run_rules(rows, baseline, "v2")}
        self.assertIn("RULE-SPLIT-SOURCE", names)

    def test_measurement_has_no_false_alarm_on_quiet_logs(self):
        from olcum import measure
        rows, score = measure()
        self.assertEqual(score["fp"], 0)
        self.assertEqual(score["fn"], 0)
        self.assertEqual(score["tpr"], 1)
        self.assertEqual(score["fpr"], 0)
        self.assertEqual(len(rows), 7)

    def test_replay_refuses_a_remote_host(self):
        command = [sys.executable, str(ROOT / "lab" / "replay.py"), "--host", "example.com"]
        completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(completed.returncode, 2)
        self.assertIn("127.0.0.1", completed.stderr)


if __name__ == "__main__":
    unittest.main()
