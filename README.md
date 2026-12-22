# Student Performance Analysis

A Python + SQL data-analysis project that explores how **study hours** and
**attendance** relate to **marks**.

> ⚠️ **Data note:** `data/students_synthetic.csv` is a **synthetic (generated)
> sample dataset** of 60 fictional students, created for learning and demo
> purposes. It does not describe real students, and the findings below are
> about this sample only.

## What it does

- Loads the CSV with Python's standard library (`csv`, `statistics`-style maths)
- Computes averages, Pearson correlation, grade bands and an at-risk flag
  (marks < 45 or attendance < 60%)
- Writes a Markdown summary and two SVG charts (no external libraries needed)
- Includes a SQL schema and 7 analysis queries (SQLite-compatible, with
  MySQL notes in the schema file)

## Findings from the sample data

| Metric | Value |
|---|---|
| Students in sample | 60 |
| Average marks | 59.8 |
| Average attendance | 71.1% |
| Average study time | 4.2 hrs/day |
| Correlation: study hours vs marks | **0.91** (strong positive) |
| Correlation: attendance vs marks | **0.80** (strong positive) |

Average marks rise clearly with study time in this sample:
**47.6** (under 3 hrs/day) → **58.1** (3–5 hrs) → **71.9** (5+ hrs).
12 of the 60 sample students are flagged at-risk.

Full generated output: [`output/summary.md`](output/summary.md)

![Average marks by study hours](output/charts/marks_by_study_hours.svg)
![Attendance vs marks](output/charts/attendance_vs_marks.svg)

## Project structure

```
student-performance-analysis/
├── analysis.py                  # analysis + chart generation (stdlib only)
├── data/
│   └── students_synthetic.csv   # synthetic sample data (60 rows)
├── sql/
│   ├── schema.sql               # table definition (SQLite / MySQL notes)
│   └── queries.sql              # 7 analysis queries
├── output/
│   ├── summary.md               # generated summary
│   └── charts/                  # generated SVG charts
└── tests/
    └── test_analysis.py         # unittest tests
```

## How to run

```bash
python3 analysis.py                      # regenerate summary + charts
python3 -m unittest discover -s tests    # run tests
```

To try the SQL: load `sql/schema.sql` into SQLite, import the CSV into the
`students` table, then run the queries in `sql/queries.sql`.

## Skills shown

Python (CSV handling, functions, correlation maths), SQL (GROUP BY, CASE,
aggregates, filtering), data cleaning/validation, unit testing, and turning
raw data into readable charts and a summary.

## Interview talking points

- Why correlation is not causation — both variables were generated together
  in this synthetic sample, so I describe the relationship, not a cause.
- How the at-risk rule (marks < 45 OR attendance < 60%) could trigger a
  follow-up list for a teacher.
- How I would extend it: real anonymised data, Pandas for larger files,
  and a Power BI dashboard on top of the SQL tables.
