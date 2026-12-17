"""KPI calculations for the operational capacity tracker (standard library only).

Usage:
    python3 scripts/kpi_calc.py [data/operational_capacity_tracker.csv]

Definitions (identical to the Tableau calculated fields in tableau-ops-dashboards):
    Manday Deficit      = Planned_Mandays - Actual_Mandays
    Efficiency %        = Actual_Mandays / Planned_Mandays * 100
    Tickets per Manday  = Tickets_Processed / Actual_Mandays
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path


def load(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("Planned_Mandays", "Actual_Mandays", "Tickets_Processed"):
            r[k] = int(r[k])
        for k in ("Shrinkage_Pct", "SLA_Compliance_Pct"):
            r[k] = float(r[k])
    return rows


def kpis(rows):
    planned = sum(r["Planned_Mandays"] for r in rows)
    actual = sum(r["Actual_Mandays"] for r in rows)
    tickets = sum(r["Tickets_Processed"] for r in rows)
    return {
        "planned": planned,
        "actual": actual,
        "deficit": planned - actual,
        "efficiency_pct": actual / planned * 100,
        "tickets_per_manday": tickets / actual,
        # weighted by actual mandays so large teams count more
        "sla_pct": sum(r["SLA_Compliance_Pct"] * r["Actual_Mandays"] for r in rows) / actual,
    }


def group(rows, key):
    g = defaultdict(list)
    for r in rows:
        g[r[key]].append(r)
    return {k: kpis(v) for k, v in sorted(g.items())}


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/operational_capacity_tracker.csv")
    rows = load(path)
    total = kpis(rows)
    print("TOTAL  planned=%(planned)d actual=%(actual)d deficit=%(deficit)d "
          "eff=%(efficiency_pct).1f%% tpm=%(tickets_per_manday).1f sla=%(sla_pct).1f%%" % total)
    for key in ("Program", "Team_Location", "Month"):
        print("\nBy", key)
        for name, k in group(rows, key).items():
            print("  %-16s deficit=%4d eff=%5.1f%% tpm=%5.1f sla=%5.1f%%" % (
                name, k["deficit"], k["efficiency_pct"], k["tickets_per_manday"], k["sla_pct"]))


if __name__ == "__main__":
    main()
