"""Unit tests for AI Career Survival Guide (New-Career)."""

from __future__ import annotations

import json
import unittest
from pathlib import Path
from types import SimpleNamespace

from career_advisor import generate_ai_plan, recommend_pivots
from career_scoring import CAREERS_CSV, calculate_crs, categorize_risk, load_and_score_careers

ROOT = Path(__file__).resolve().parents[1]


class FakeClient:
    def __init__(self, payload: dict[str, object]) -> None:
        self._payload = payload
        self.interactions = self

    def create(self, **_: object) -> SimpleNamespace:
        return SimpleNamespace(output_text=json.dumps(self._payload))


class TestCareerGuide(unittest.TestCase):
    def test_dataset_validity_and_score_bounds(self) -> None:
        rows = load_and_score_careers(CAREERS_CSV)
        self.assertGreaterEqual(len(rows), 60)
        for r in rows:
            for key in ("automation_risk", "income_stability", "barrier_to_entry", "judgment_requirement"):
                self.assertGreaterEqual(int(r[key]), 0)
                self.assertLessEqual(int(r[key]), 10)
            self.assertTrue(r["pivot_paths"], f"Missing pivot_paths for {r['career']}")
            self.assertTrue(r["top_skills"], f"Missing top_skills for {r['career']}")

    def test_crs_formula_and_categories(self) -> None:
        self.assertEqual(
            calculate_crs(
                {"income_stability": 10, "barrier_to_entry": 10, "judgment_requirement": 10, "automation_risk": 1}
            ),
            29,
        )
        self.assertEqual(categorize_risk(20), "Highly Resilient")
        self.assertEqual(categorize_risk(15), "Resilient")
        self.assertEqual(categorize_risk(10), "Moderate")
        self.assertEqual(categorize_risk(9), "High Risk")

    def test_offline_pivot_advisor_and_mocked_ai(self) -> None:
        rows = load_and_score_careers(CAREERS_CSV)
        rec = recommend_pivots(rows, current_role="Junior Content Writer")
        self.assertIsNotNone(rec["current_role"])
        self.assertEqual(len(rec["recommended_pivots"]), 3)
        self.assertGreater(int(rec["recommended_pivots"][0]["crs"]), int(rec["current_role"]["crs"]))  # type: ignore[index]

        fake = FakeClient(
            {
                "recommended_role": "UX Researcher",
                "why_it_wins": "Human empathy and field usability testing resist automation.",
                "plan_90_days": ["Week 1-4: Study UX", "Week 5-8: Run 3 user studies", "Week 9-12: Publish portfolio"],
            }
        )
        ai_plan, warn = generate_ai_plan(
            current_role="Junior Content Writer",
            skills="writing, interviews",
            recommendation=rec,
            client=fake,
        )
        self.assertIsNone(warn)
        self.assertEqual(ai_plan["recommended_role"], "UX Researcher")  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
