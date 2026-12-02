"""CC0. Rebuild per-arm coverage and unplanned events from results/ledger.jsonl alone (SA-SD-GPT-01). PROPOSED.

Reads no precomputed conclusion: only the ledger rows. Prints, per arm, the field-rule outcome counts,
field-rule coverage (PASS + FAIL over all rule outcomes), and change events by outcome and
classification, with the perturbations they occur in.

    python3 experimental/assessor_reliability_factors/reconstruct.py
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

rows = [json.loads(line) for line in (Path(__file__).resolve().parent / "results/ledger.jsonl").open()]
by_arm = defaultdict(list)
for row in rows:
    by_arm[row["arm"]].append(row)
for arm, items in by_arm.items():
    rule = Counter(o for r in items if r["rule_outcome"] for o in r["rule_outcome"].values())
    total = sum(rule.values())
    events = Counter((r["change_outcome"], r["unplanned_change_classification"]) for r in items if r["observed_change"])
    unplanned = sorted((r["perturbation_id"], r["field_path"], r["change_outcome"]) for r in items
                       if r["observed_change"] and r["unplanned_change_classification"] != "PLANNED")
    print(f"{arm}: rule outcomes {dict(sorted(rule.items()))}; coverage {rule['PASS'] + rule['FAIL']}/{total}; "
          f"ineligible perturbations {len({r['perturbation_id'] for r in items if not r['eligibility']})}")
    print(f"  change events {dict(sorted((f'{a}/{b}', n) for (a, b), n in events.items()))}")
    for u in unplanned:
        print("  unplanned:", " / ".join(u))
