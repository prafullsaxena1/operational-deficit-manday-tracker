"""Generate the synthetic operational capacity dataset.

All values are randomly generated (seeded, reproducible). No real employer,
client or customer data is used.

Usage:
    python3 scripts/generate_synthetic_data.py [output.csv]
"""
import csv
import random
import sys
from pathlib import Path

SEED = 2025
MONTHS = ["2025-%02d" % m for m in range(1, 13)]
PROGRAMS = {
    # program: (base planned mandays per location, tickets per manday)
    "Maps QC": (520, 46),
    "POI Validation": (410, 58),
    "Routing Ops": (330, 34),
}
LOCATIONS = {"Hyderabad": 1.00, "Gurugram": 0.72}
# Seasonal pressure on absence (festive / year-end months lose more capacity)
SEASON = {1: 0.5, 2: 0.0, 3: 0.3, 4: 0.0, 5: 0.4, 6: 0.2,
          7: 0.0, 8: 0.6, 9: 0.2, 10: 1.2, 11: 0.8, 12: 1.5}

HEADER = ["Month", "Program", "Team_Location", "Planned_Mandays",
          "Actual_Mandays", "Shrinkage_Pct", "Tickets_Processed",
          "SLA_Compliance_Pct"]


def build_rows(seed=SEED):
    rnd = random.Random(seed)
    rows = []
    for month in MONTHS:
        m = int(month[-2:])
        for program, (base, tpm) in PROGRAMS.items():
            for loc, scale in LOCATIONS.items():
                planned = round(base * scale * rnd.uniform(0.96, 1.04))
                # planned shrinkage = leave + absence, % of planned mandays
                shrink = 6.5 + SEASON[m] * 1.6 + rnd.uniform(-1.2, 1.8)
                # unplanned extra loss (attrition gaps, ramp-up), % of planned
                extra = rnd.uniform(0.0, 3.5)
                actual = round(planned * (1 - (shrink + extra) / 100))
                tickets = round(actual * tpm * rnd.uniform(0.93, 1.07))
                deficit_pct = (planned - actual) / planned * 100
                sla = 99.2 - max(0.0, deficit_pct - 8.0) * 0.55 + rnd.uniform(-0.8, 0.6)
                rows.append([month, program, loc, planned, actual,
                             round(shrink, 1), tickets,
                             round(min(sla, 99.9), 1)])
    return rows


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "data/operational_capacity_tracker.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = build_rows()
    with out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(rows)
    print("wrote %d rows -> %s" % (len(rows), out))


if __name__ == "__main__":
    main()
