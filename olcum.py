# -*- coding: utf-8 -*-
"""Measure false positives, false negatives, TPR and FPR on the sample logs."""

from pathlib import Path

from detector import load_events
from rules import run_rules

ROOT = Path(__file__).resolve().parent

# True means the log is an attack sample. False means it should stay quiet.
CASES = [
    ("samples/attack.log", True),
    ("samples/evasion_slow.log", True),
    ("samples/atlatma_yeni_ip.log", True),
    ("samples/atlatma_iki_ip.log", True),
    ("samples/atlatma_rotate.log", True),
    ("samples/benign.log", False),
    ("samples/atlatma_tanidik_ip.log", False),
]


def alert_count(path):
    events, _ = load_events(ROOT / path)
    baseline, _ = load_events(ROOT / "samples" / "baseline.log")
    return len(run_rules(events, baseline, "v2"))


def measure():
    tp = fp = fn = tn = 0
    rows = []
    for path, attack in CASES:
        count = alert_count(path)
        flagged = count > 0
        if attack and flagged:
            tp += 1
            mark = "TP"
        elif attack and not flagged:
            fn += 1
            mark = "FN"
        elif not attack and flagged:
            fp += 1
            mark = "FP"
        else:
            tn += 1
            mark = "TN"
        rows.append((path, attack, count, mark))
    tpr = tp / (tp + fn) if (tp + fn) else 0
    fpr = fp / (fp + tn) if (fp + tn) else 0
    return rows, {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "tpr": tpr, "fpr": fpr}


def main():
    rows, score = measure()
    print("kayit  saldiri  alarm  sonuc")
    for path, attack, count, mark in rows:
        print(f"{path}  {int(attack)}  {count}  {mark}")
    print(
        f"TP {score['tp']}  FP {score['fp']}  FN {score['fn']}  TN {score['tn']}  "
        f"TPR {score['tpr']:.2f}  FPR {score['fpr']:.2f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
