"""Analyse a SYNTHETIC student dataset (marks, attendance, study hours).

The CSV in data/ is generated sample data for learning/demo purposes only.
It does not describe real students.

Run:  python3 analysis.py
Writes output/summary.md and two SVG charts in output/charts/.
Uses only the Python standard library.
"""
import csv
import math
import os
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data", "students_synthetic.csv")
OUT = os.path.join(BASE, "output")


def load_students(path=DATA):
    """Read the CSV and return a list of dicts with numeric fields converted."""
    students = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            students.append({
                "student_id": row["student_id"],
                "student_name": row["student_name"],
                "subject": row["subject"],
                "marks": float(row["marks"]),
                "attendance": float(row["attendance_percent"]),
                "study_hours": float(row["study_hours_per_day"]),
            })
    return students


def average(values):
    return sum(values) / len(values) if values else 0.0


def correlation(xs, ys):
    """Pearson correlation coefficient (-1 to 1). 0 if no variation."""
    if len(xs) != len(ys) or len(xs) < 2:
        return 0.0
    mx, my = average(xs), average(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0


def study_bucket(hours):
    if hours < 3:
        return "Under 3 hrs"
    if hours < 5:
        return "3-5 hrs"
    return "5+ hrs"


def group_average(students, key_fn, value="marks"):
    groups = defaultdict(list)
    for s in students:
        groups[key_fn(s)].append(s[value])
    return {k: round(average(v), 1) for k, v in groups.items()}


def grade_band(marks):
    if marks >= 75:
        return "Distinction (75+)"
    if marks >= 60:
        return "First division (60-74)"
    if marks >= 45:
        return "Pass (45-59)"
    return "Below 45"


def summarise(students):
    marks = [s["marks"] for s in students]
    return {
        "count": len(students),
        "avg_marks": round(average(marks), 1),
        "avg_attendance": round(average([s["attendance"] for s in students]), 1),
        "avg_study_hours": round(average([s["study_hours"] for s in students]), 1),
        "corr_study_marks": round(correlation([s["study_hours"] for s in students], marks), 2),
        "corr_attendance_marks": round(correlation([s["attendance"] for s in students], marks), 2),
        "by_study_bucket": group_average(students, lambda s: study_bucket(s["study_hours"])),
        "by_subject": group_average(students, lambda s: s["subject"]),
        "grade_bands": {b: sum(1 for s in students if grade_band(s["marks"]) == b)
                        for b in ["Distinction (75+)", "First division (60-74)",
                                  "Pass (45-59)", "Below 45"]},
        "at_risk": [s for s in students if s["marks"] < 45 or s["attendance"] < 60],
    }


# --- tiny SVG chart helpers (no external libraries) -------------------------

def bar_chart_svg(title, data, path):
    items = list(data.items())
    width, height, pad = 560, 320, 48
    max_v = max(v for _, v in items) or 1
    bar_w = (width - 2 * pad) / len(items) * 0.6
    step = (width - 2 * pad) / len(items)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'font-family="sans-serif" font-size="12">',
             f'<rect width="100%" height="100%" fill="white"/>',
             f'<text x="{width/2}" y="24" text-anchor="middle" font-size="15" '
             f'font-weight="bold">{title}</text>']
    for i, (label, value) in enumerate(items):
        h = (height - 2 * pad) * value / max_v
        x = pad + i * step + (step - bar_w) / 2
        y = height - pad - h
        parts.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bar_w:.0f}" height="{h:.0f}" fill="#4f7cff"/>')
        parts.append(f'<text x="{x + bar_w/2:.0f}" y="{y - 6:.0f}" text-anchor="middle">{value}</text>')
        parts.append(f'<text x="{x + bar_w/2:.0f}" y="{height - pad + 16}" text-anchor="middle">{label}</text>')
    parts.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def scatter_svg(title, students, path):
    width, height, pad = 560, 340, 48
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'font-family="sans-serif" font-size="12">',
             f'<rect width="100%" height="100%" fill="white"/>',
             f'<text x="{width/2}" y="24" text-anchor="middle" font-size="15" '
             f'font-weight="bold">{title}</text>',
             f'<line x1="{pad}" y1="{height-pad}" x2="{width-pad}" y2="{height-pad}" stroke="#999"/>',
             f'<line x1="{pad}" y1="{pad}" x2="{pad}" y2="{height-pad}" stroke="#999"/>',
             f'<text x="{width/2}" y="{height-8}" text-anchor="middle">Attendance %</text>',
             f'<text x="14" y="{height/2}" text-anchor="middle" '
             f'transform="rotate(-90 14 {height/2})">Marks</text>']
    for s in students:
        x = pad + (s["attendance"] - 40) / 60 * (width - 2 * pad)
        y = height - pad - s["marks"] / 100 * (height - 2 * pad)
        parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#ff7a59" fill-opacity="0.75"/>')
    parts.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def main():
    students = load_students()
    s = summarise(students)
    os.makedirs(os.path.join(OUT, "charts"), exist_ok=True)
    order = ["Under 3 hrs", "3-5 hrs", "5+ hrs"]
    bar_chart_svg("Average marks by daily study hours (synthetic data)",
                  {k: s["by_study_bucket"][k] for k in order if k in s["by_study_bucket"]},
                  os.path.join(OUT, "charts", "marks_by_study_hours.svg"))
    scatter_svg("Attendance vs marks (synthetic data)", students,
                os.path.join(OUT, "charts", "attendance_vs_marks.svg"))

    lines = [
        "# Summary (synthetic sample data)",
        "",
        "> Generated by `analysis.py` from `data/students_synthetic.csv`.",
        "> This is synthetic demo data, not real students.",
        "",
        f"- Students in sample: **{s['count']}**",
        f"- Average marks: **{s['avg_marks']}**",
        f"- Average attendance: **{s['avg_attendance']}%**",
        f"- Average study time: **{s['avg_study_hours']} hrs/day**",
        f"- Correlation, study hours vs marks: **{s['corr_study_marks']}**",
        f"- Correlation, attendance vs marks: **{s['corr_attendance_marks']}**",
        "",
        "## Average marks by study-hours group",
        "",
        "| Group | Average marks |",
        "|---|---|",
    ]
    lines += [f"| {k} | {s['by_study_bucket'][k]} |" for k in order if k in s["by_study_bucket"]]
    lines += ["", "## Average marks by subject", "", "| Subject | Average marks |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in sorted(s["by_subject"].items(), key=lambda x: -x[1])]
    lines += ["", "## Grade bands", "", "| Band | Students |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in s["grade_bands"].items()]
    lines += ["", f"## At-risk flag (marks < 45 or attendance < 60%): {len(s['at_risk'])} students", ""]
    lines += [f"- {r['student_id']} ({r['subject']}): marks {r['marks']:.0f}, "
              f"attendance {r['attendance']:.0f}%" for r in s["at_risk"]]
    lines.append("")
    with open(os.path.join(OUT, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Analysed {s['count']} synthetic records. "
          f"Avg marks {s['avg_marks']}, study/marks correlation {s['corr_study_marks']}.")
    print("Wrote output/summary.md and output/charts/*.svg")


if __name__ == "__main__":
    main()
