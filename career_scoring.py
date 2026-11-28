"""Score careers on AI resilience (CRS), export JSON/CSV, and update README.md."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAREERS_CSV = ROOT / "careers.csv"
OUTPUT_CSV = ROOT / "career_rankings_output.csv"
JSON_PATH = ROOT / "data" / "careers.json"
README_PATH = ROOT / "README.md"

STATS_START = "<!-- CAREER_STATS:START -->"
STATS_END = "<!-- CAREER_STATS:END -->"
TABLE_START = "<!-- CAREER_TABLE:START -->"
TABLE_END = "<!-- CAREER_TABLE:END -->"
RISK_START = "<!-- CAREER_RISK:START -->"
RISK_END = "<!-- CAREER_RISK:END -->"


def calculate_crs(row: dict[str, object]) -> int:
    """CRS = (Income Stability + Barrier to Entry + Judgment Requirement) - Automation Risk."""
    return (
        int(row["income_stability"])
        + int(row["barrier_to_entry"])
        + int(row["judgment_requirement"])
        - int(row["automation_risk"])
    )


def categorize_risk(score: int) -> str:
    if score >= 20:
        return "Highly Resilient"
    if score >= 15:
        return "Resilient"
    if score >= 10:
        return "Moderate"
    return "High Risk"


def load_and_score_careers(csv_path: Path = CAREERS_CSV) -> list[dict[str, object]]:
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        scored: list[dict[str, object]] = []
        for raw in reader:
            row: dict[str, object] = {
                "career": str(raw["career"]).strip(),
                "domain": str(raw.get("domain") or "General").strip(),
                "automation_risk": int(raw["automation_risk"]),
                "income_stability": int(raw["income_stability"]),
                "barrier_to_entry": int(raw["barrier_to_entry"]),
                "judgment_requirement": int(raw["judgment_requirement"]),
                "ai_impact": str(raw.get("ai_impact") or "Augmented (10x)").strip(),
                "pivot_paths": [p.strip() for p in str(raw.get("pivot_paths") or "").split(";") if p.strip()],
                "top_skills": [s.strip() for s in str(raw.get("top_skills") or "").split(";") if s.strip()],
                "human_edge": str(raw.get("human_edge") or "").strip(),
            }
            crs = calculate_crs(row)
            row["crs"] = crs
            row["category"] = categorize_risk(crs)
            scored.append(row)

    scored.sort(key=lambda r: (int(r["crs"]), -int(r["automation_risk"]), str(r["career"])), reverse=True)
    for idx, item in enumerate(scored, start=1):
        item["rank"] = idx
    return scored


def write_rankings_csv(rows: list[dict[str, object]], output_path: Path = OUTPUT_CSV) -> None:
    fields = [
        "rank",
        "career",
        "domain",
        "crs",
        "category",
        "ai_impact",
        "automation_risk",
        "income_stability",
        "barrier_to_entry",
        "judgment_requirement",
        "pivot_paths",
        "top_skills",
        "human_edge",
    ]
    with output_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for r in rows:
            writer.writerow(
                {
                    **{k: r[k] for k in fields if k not in {"pivot_paths", "top_skills"}},
                    "pivot_paths": "; ".join(r["pivot_paths"]),  # type: ignore[arg-type]
                    "top_skills": "; ".join(r["top_skills"]),  # type: ignore[arg-type]
                }
            )


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    return pattern.sub(f"{start}\n{body}\n{end}", text, count=1) if pattern.search(text) else text


def _esc(val: str) -> str:
    return val.replace("|", "\\|").replace("\n", " ").strip()


def update_readme(rows: list[dict[str, object]], readme_path: Path = README_PATH) -> None:
    if not readme_path.exists():
        return
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    by_cat = Counter(str(r["category"]) for r in rows)
    by_impact = Counter(str(r["ai_impact"]) for r in rows)

    stats_md = (
        f"- **Last Updated:** {today} (UTC)\n"
        f"- **Careers Analyzed:** {len(rows)} across {len({r['domain'] for r in rows})} domains\n"
        f"- **Resilience Tiers:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_cat.most_common()) + "\n"
        f"- **AI Impact Split:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_impact.most_common())
    )

    top_lines = [
        "| # | Career | Domain | CRS | Tier | AI Impact | Human Edge |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows[:15]:
        top_lines.append(
            f"| {r['rank']} | **{_esc(str(r['career']))}** | {_esc(str(r['domain']))} | "
            f"**{r['crs']}** | `{r['category']}` | {_esc(str(r['ai_impact']))} | {_esc(str(r['human_edge']))} |"
        )

    at_risk = sorted(rows, key=lambda r: (int(r["crs"]), -int(r["automation_risk"])))[:10]
    risk_lines = [
        "| Career | CRS | Risk Score | Recommended Pivot Paths | Key Skills to Learn |",
        "| --- | --- | --- | --- | --- |",
    ]
    for r in at_risk:
        pivots = ", ".join(r["pivot_paths"][:3])  # type: ignore[index]
        skills = ", ".join(r["top_skills"][:3])  # type: ignore[index]
        risk_lines.append(
            f"| **{_esc(str(r['career']))}** | `{r['crs']}` | {r['automation_risk']}/10 | "
            f"{_esc(pivots)} | {_esc(skills)} |"
        )

    content = readme_path.read_text(encoding="utf-8")
    content = _replace_block(content, STATS_START, STATS_END, stats_md)
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(top_lines))
    content = _replace_block(content, RISK_START, RISK_END, "\n".join(risk_lines))
    readme_path.write_text(content, encoding="utf-8")


def run_pipeline(
    *,
    csv_path: Path = CAREERS_CSV,
    output_csv: Path = OUTPUT_CSV,
    json_path: Path = JSON_PATH,
    readme_path: Path = README_PATH,
) -> list[dict[str, object]]:
    rows = load_and_score_careers(csv_path)
    write_rankings_csv(rows, output_csv)

    json_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "as_of_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total": len(rows),
        "careers": rows,
    }
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    update_readme(rows, readme_path)
    return rows


def main() -> int:
    rows = run_pipeline()
    print(f"\n=== AI Career Survival Guide ({len(rows)} careers) ===\n")
    print("Top 10 Most Resilient Careers:")
    for r in rows[:10]:
        print(f"  {r['rank']:>2}. {r['career']:<30} CRS={r['crs']:>2} ({r['category']})")
    print(f"\nExported rankings to '{OUTPUT_CSV.name}' and '{JSON_PATH.relative_to(ROOT)}'.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
