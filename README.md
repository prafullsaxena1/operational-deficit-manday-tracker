# Operational Deficit & Manday Tracker

Synthetic capacity-planning dataset and KPI scripts for analysing **manday deficit, shrinkage, throughput and SLA compliance** across delivery programs and locations.

> All data in this repository is **synthetic** (randomly generated, seeded). It contains no real employer, client or customer data.

By **Prafull Saxena** — Data Visualization & MIS Analyst (Apple Maps, Waymo & Google Maps Ops @ Cognizant)
[LinkedIn](https://www.linkedin.com/in/prafull-saxena) · [Tableau Public](https://public.tableau.com/app/profile/prafull.saxena1791/vizzes) · prafullsaxena1@gmail.com

## What it answers

- How many mandays did we plan vs deliver, and where is the gap (program, location, month)?
- Is shrinkage (leave and absence) the only driver, or is there unplanned loss on top?
- Does a larger deficit hurt SLA compliance?

## Data dictionary (`data/operational_capacity_tracker.csv`, 72 rows)

| Column | Meaning |
|---|---|
| `Month` | `YYYY-MM`, Jan–Dec 2025 |
| `Program` | Maps QC, POI Validation, Routing Ops |
| `Team_Location` | Hyderabad, Gurugram |
| `Planned_Mandays` | Capacity planned for the month |
| `Actual_Mandays` | Capacity actually delivered |
| `Shrinkage_Pct` | Planned-type loss (leave, absence) as % of planned mandays |
| `Tickets_Processed` | Throughput |
| `SLA_Compliance_Pct` | Share of tickets within SLA |

## KPI definitions

| KPI | Formula |
|---|---|
| Manday Deficit | `Planned_Mandays - Actual_Mandays` |
| Efficiency % | `Actual_Mandays / Planned_Mandays * 100` |
| Tickets per Manday | `Tickets_Processed / Actual_Mandays` |
| Unplanned loss % | `Deficit % - Shrinkage_Pct` (gap beyond planned shrinkage) |

## Run it

```bash
python3 scripts/generate_synthetic_data.py data/operational_capacity_tracker.csv   # rebuild data
python3 scripts/kpi_calc.py data/operational_capacity_tracker.csv                  # KPI summary
```

Python 3 standard library only. Sample result: 26,023 planned vs 23,576 actual mandays, deficit 2,447, efficiency 90.6%.

## Related

- [tableau-ops-dashboards](https://github.com/prafullsaxena1/tableau-ops-dashboards) — dashboard layout and KPI documentation
- [excel-vba-reporting-helpers](https://github.com/prafullsaxena1/excel-vba-reporting-helpers) — reporting automation snippets

Topics: `data-analytics` `business-intelligence` `capacity-planning` `workforce-analytics` `kpi` `tableau` `python` `synthetic-data` `mis-reporting`
