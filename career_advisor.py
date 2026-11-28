"""Interactive CLI Career Pivot Advisor (works offline or with optional Gemini AI)."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

from career_scoring import CAREERS_CSV, load_and_score_careers

DEFAULT_MODEL = "gemini-4-hydrogen"


def find_career(rows: list[dict[str, object]], query: str) -> dict[str, object] | None:
    q = query.strip().lower()
    if not q:
        return None
    for r in rows:
        if str(r["career"]).lower() == q:
            return r
    for r in rows:
        if q in str(r["career"]).lower():
            return r
    return None


def recommend_pivots(
    rows: list[dict[str, object]],
    *,
    current_role: str | None = None,
    domain: str | None = None,
    limit: int = 3,
) -> dict[str, object]:
    """Recommend higher-CRS transition paths from ``careers.csv`` offline."""
    matched = find_career(rows, current_role) if current_role else None
    by_name = {str(r["career"]).lower(): r for r in rows}
    suggestions: list[dict[str, object]] = []

    if matched:
        for pivot_name in matched.get("pivot_paths", []):  # type: ignore[attr-defined]
            target = by_name.get(str(pivot_name).lower())
            if target:
                suggestions.append(target)

    if len(suggestions) < limit:
        target_domain = (domain or (str(matched["domain"]) if matched else "")).lower()
        pool = [
            r
            for r in rows
            if (not matched or r["career"] != matched["career"])
            and r not in suggestions
            and (not target_domain or target_domain in str(r["domain"]).lower())
        ]
        if not pool:
            pool = [r for r in rows if r not in suggestions and (not matched or r["career"] != matched["career"])]
        suggestions.extend(pool[: limit - len(suggestions)])

    return {
        "current_role": matched,
        "recommended_pivots": suggestions[:limit],
        "roadmap_90_days": [
            "Days 1–30: Audit repetitive tasks in your current role and learn foundational skills for your top pivot target.",
            "Days 31–60: Build 1–2 real portfolio projects combining AI tools with human judgment/domain context.",
            "Days 61–90: Publish your work publicly (GitHub / case studies) and target roles emphasizing ownership & trust.",
        ],
    }


def generate_ai_plan(
    *,
    current_role: str,
    skills: str,
    recommendation: dict[str, object],
    model: str = DEFAULT_MODEL,
    api_key: str | None = None,
    client: Any | None = None,
) -> tuple[dict[str, object] | None, str | None]:
    """Generate a personalized 90-day transition plan via Gemini Interactions API."""
    key = api_key or os.environ.get("GEMINI_API_KEY")
    if client is None:
        if not key:
            return None, "GEMINI_API_KEY not set; showing offline transition plan."
        try:
            from google import genai  # type: ignore[import-not-found]
        except ImportError:
            return None, "google-genai not installed; showing offline transition plan."
        client = genai.Client(api_key=key)

    pivots = [str(p["career"]) for p in recommendation["recommended_pivots"]]  # type: ignore[index]
    prompt = (
        f"A worker currently in '{current_role}' (skills: '{skills or 'general'}') wants to pivot to an AI-resilient career.\n"
        f"Top scored resilient candidates from our Career Resilience Model: {', '.join(pivots)}.\n"
        "Return a concise JSON object with 'recommended_role', 'why_it_wins', and a 3-step 'plan_90_days' array."
    )
    try:
        interaction = client.interactions.create(
            model=model,
            input=prompt,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": {
                    "type": "object",
                    "properties": {
                        "recommended_role": {"type": "string"},
                        "why_it_wins": {"type": "string"},
                        "plan_90_days": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["recommended_role", "why_it_wins", "plan_90_days"],
                },
            },
        )
        return json.loads(interaction.output_text or "{}"), None
    except Exception as exc:  # noqa: BLE001
        return None, f"Gemini advisor failed ({exc}); showing offline plan."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="AI Career Pivot Advisor")
    parser.add_argument("--from", dest="current_role", help="Your current or target role (e.g. 'Junior Content Writer')")
    parser.add_argument("--domain", help="Preferred domain (e.g. 'Tech & AI', 'Healthcare', 'Skilled Trades')")
    parser.add_argument("--skills", default="", help="Comma-separated current skills")
    parser.add_argument("--ai", action="store_true", help="Generate custom 90-day AI roadmap via Gemini")
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    rows = load_and_score_careers(CAREERS_CSV)
    rec = recommend_pivots(rows, current_role=args.current_role, domain=args.domain)
    ai_plan = None
    warning = None
    if args.ai and args.current_role:
        ai_plan, warning = generate_ai_plan(
            current_role=args.current_role,
            skills=args.skills,
            recommendation=rec,
        )

    if args.json_output:
        print(json.dumps({"recommendation": rec, "ai_plan": ai_plan, "warning": warning}, indent=2))
        return 0

    if warning:
        print(f"Note: {warning}")
    current = rec["current_role"]
    if current:
        print(f"\nCurrent Role: {current['career']} — CRS {current['crs']} ({current['category']})")  # type: ignore[index]
        print(f"AI Impact: {current['ai_impact']} | Why: {current['human_edge']}\n")  # type: ignore[index]

    print("Top Recommended Resilient Pivots:")
    for idx, p in enumerate(rec["recommended_pivots"], start=1):  # type: ignore[arg-type]
        skills_str = ", ".join(p["top_skills"])
        print(f"  {idx}. {p['career']} — CRS {p['crs']} ({p['category']}) | {p['ai_impact']}")
        print(f"     Skills to learn: {skills_str}")

    steps = ai_plan["plan_90_days"] if ai_plan else rec["roadmap_90_days"]
    print("\n90-Day Transition Plan:")
    for step in steps:  # type: ignore[attr-defined]
        print(f"  - {step}")
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
