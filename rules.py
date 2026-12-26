# -*- coding: utf-8 -*-
"""Detection rules for the remote-login lab.

v1 is the first version. It only watches a short window.
v2 is the version after the slow-attempt check. The windows are wider,
and a slow burst rule was added.
"""

from datetime import datetime, timedelta

PROFILES = {
    "v1": {"burst_window": 600, "burst_count": 5, "pair_window": 900, "slow_window": None, "slow_count": None},
    "v2": {"burst_window": 600, "burst_count": 5, "pair_window": 7200, "slow_window": 7200, "slow_count": 4},
}


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def run_rules(events, baseline, profile_name="v2"):
    profile = PROFILES[profile_name]
    alerts = []
    alerts.extend(fail_burst(events, profile, "RULE-FAIL-BURST", profile["burst_window"], profile["burst_count"]))
    if profile["slow_window"]:
        alerts.extend(fail_burst(events, profile, "RULE-SLOW-BURST", profile["slow_window"], profile["slow_count"]))
    alerts.extend(fail_then_success(events, profile))
    if profile_name == "v2":
        alerts.extend(user_fail_then_success(events, profile))
    alerts.extend(new_source(events, baseline))
    alerts.extend(odd_hour(events))
    alerts.extend(dormant(events, baseline))
    alerts.sort(key=lambda item: (item["timestamp"], item["rule"]))
    return alerts


def fail_burst(events, profile, rule, window, count):
    del profile
    alerts = []
    fails = [item for item in events if item["result"] == "failed"]
    seen = set()
    for index, item in enumerate(fails):
        start = parse_time(item["timestamp"])
        group = [
            other
            for other in fails[index:]
            if other["source"] == item["source"]
            and other["user"] == item["user"]
            and parse_time(other["timestamp"]) - start <= timedelta(seconds=window)
        ]
        key = (rule, item["source"], item["user"], item["timestamp"])
        if len(group) >= count and key not in seen:
            seen.add(key)
            alerts.append(
                alert(
                    group[-1],
                    rule,
                    "T1110",
                    "high",
                    f"{len(group)} failed logins for {item['user']} from {item['source']} within {window // 60} minutes.",
                )
            )
            # One alert per source and user is enough for this window start.
            # Later starts for the same burst are skipped by the seen key only
            # for the same first timestamp, so mark the source as handled.
            for other in group:
                seen.add((rule, other["source"], other["user"], other["timestamp"]))
    return alerts


def fail_then_success(events, profile):
    alerts = []
    window = timedelta(seconds=profile["pair_window"])
    for item in events:
        if item["result"] != "accepted":
            continue
        when = parse_time(item["timestamp"])
        fails = [
            other
            for other in events
            if other["result"] == "failed"
            and other["source"] == item["source"]
            and other["user"] == item["user"]
            and timedelta(0) <= when - parse_time(other["timestamp"]) <= window
        ]
        if len(fails) >= 3:
            alerts.append(
                alert(
                    item,
                    "RULE-FAIL-THEN-SUCCESS",
                    "T1078",
                    "high",
                    f"{len(fails)} failed logins for {item['user']} from {item['source']} were followed by a successful login.",
                )
            )
    return alerts


def user_fail_then_success(events, profile):
    """Catch failures split across addresses, then a success for the same user."""
    alerts = []
    window = timedelta(seconds=profile["pair_window"])
    for item in events:
        if item["result"] != "accepted":
            continue
        when = parse_time(item["timestamp"])
        fails = [
            other
            for other in events
            if other["result"] == "failed"
            and other["user"] == item["user"]
            and other["source"] != item["source"]
            and timedelta(0) <= when - parse_time(other["timestamp"]) <= window
        ]
        sources = {other["source"] for other in fails}
        if len(fails) >= 3 and len(sources) >= 2:
            alerts.append(
                alert(
                    item,
                    "RULE-SPLIT-SOURCE",
                    "T1110",
                    "high",
                    f"{len(fails)} failed logins for {item['user']} came from {len(sources)} other addresses, then the login succeeded from {item['source']}.",
                )
            )
    return alerts


def new_source(events, baseline):
    known = {(item["user"], item["source"]) for item in baseline if item["result"] == "accepted"}
    alerts = []
    for item in events:
        if item["result"] != "accepted":
            continue
        if (item["user"], item["source"]) not in known:
            alerts.append(
                alert(
                    item,
                    "RULE-NEW-SOURCE",
                    "T1078",
                    "medium",
                    f"{item['user']} logged in from {item['source']}, which is not in the baseline for this account.",
                )
            )
    return alerts


def odd_hour(events):
    alerts = []
    for item in events:
        if item["result"] != "accepted":
            continue
        hour = parse_time(item["timestamp"]).hour
        if hour < 7 or hour >= 20:
            alerts.append(
                alert(
                    item,
                    "RULE-ODD-HOUR",
                    "T1078",
                    "medium",
                    f"{item['user']} logged in at {item['timestamp']}, outside 07:00-20:00.",
                )
            )
    return alerts


def dormant(events, baseline, days=30):
    last_seen = {}
    for item in baseline:
        if item["result"] != "accepted":
            continue
        stamp = parse_time(item["timestamp"])
        if item["user"] not in last_seen or stamp > last_seen[item["user"]]:
            last_seen[item["user"]] = stamp
    alerts = []
    for item in events:
        if item["result"] != "accepted" or item["user"] not in last_seen:
            continue
        gap = parse_time(item["timestamp"]) - last_seen[item["user"]]
        if gap >= timedelta(days=days):
            alerts.append(
                alert(
                    item,
                    "RULE-DORMANT",
                    "T1078",
                    "high",
                    f"{item['user']} logged in after {gap.days} days without a baseline login.",
                )
            )
    return alerts


def alert(item, rule, attack_id, severity, evidence):
    return {
        "timestamp": item["timestamp"],
        "source": item["source"],
        "rule": rule,
        "attack_id": attack_id,
        "severity": severity,
        "evidence": evidence,
    }
