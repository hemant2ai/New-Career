# 🧭 AI Career Survival Guide (2026)

[![CI Validation & Tests](https://github.com/hemant2ai/New-Career/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/New-Career/actions/workflows/ci.yml)

**Confused about your career because of AI?** This repository provides a structured scoring framework, **60+ analyzed careers**, **concrete pivot paths**, an **interactive Career Pivot Quiz**, and an optional **AI Transition Advisor**.

- **Interactive Career Explorer & Quiz (GitHub Pages):** [`https://hemant2ai.github.io/New-Career/`](https://hemant2ai.github.io/New-Career/)
- **Dataset:** [`careers.csv`](careers.csv) & [`career_rankings_output.csv`](career_rankings_output.csv)

---

## 🧠 Core Hypothesis

Artificial Intelligence is automating predictable, repetitive, rule-based work — especially entry-level digital execution. Careers remain resilient when they combine:

- **Low automation feasibility**
- **High income stability**
- **Strong barriers to entry** (licensing, physical skill, deep systems complexity)
- **High human judgment & accountability**

> **Execution scales with AI. Judgment, physical presence, and authority do not.**

---

## 📊 Career Resilience Score (CRS)

Each career is scored across four `0–10` parameters:

```text
CRS = (Income Stability + Barrier to Entry + Judgment Requirement) − Automation Risk
```

| CRS Range | Tier | Meaning |
| --- | --- | --- |
| `20+` | `Highly Resilient` | Strong human edge, licensing, physical mastery, or high-judgment ownership |
| `15–19` | `Resilient` | Augmented by AI (`10x` leverage) for skilled practitioners |
| `10–14` | `Moderate` | Entry tasks automating; requires specializing upward |
| `< 10` | `High Risk` | High routine-task exposure — prioritize a structured pivot |

<!-- CAREER_STATS:START -->
- **Last Updated:** 2026-11-28 (UTC)
- **Careers Analyzed:** 68 across 6 domains
- **Resilience Tiers:** Highly Resilient (`38`), Resilient (`15`), High Risk (`12`), Moderate (`3`)
- **AI Impact Split:** AI-Proof / Human-Trust (`28`), Augmented (10x) (`28`), High Automation Risk (`12`)
<!-- CAREER_STATS:END -->

---

## 🏆 Top 15 Most Resilient Careers

<!-- CAREER_TABLE:START -->
| # | Career | Domain | CRS | Tier | AI Impact | Human Edge |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Surgeon** | Healthcare | **29** | `Highly Resilient` | AI-Proof / Human-Trust | Extreme stakes, anatomy, and physical skill resist automation. |
| 2 | **Judge** | Finance & Law | **29** | `Highly Resilient` | AI-Proof / Human-Trust | Constitutional authority and moral judgment stay strictly human. |
| 3 | **Doctor** | Healthcare | **27** | `Highly Resilient` | AI-Proof / Human-Trust | Bodily care, licensing, and life-critical decisions stay human-anchored. |
| 4 | **Patent Attorney** | Finance & Law | **26** | `Highly Resilient` | AI-Proof / Human-Trust | Dual technical + legal bar barrier is deeply defensible. |
| 5 | **Public Health Director** | Healthcare | **25** | `Highly Resilient` | AI-Proof / Human-Trust | Public trust and cross-agency crisis leadership cannot be automated. |
| 6 | **Forensic Auditor** | Finance & Law | **25** | `Highly Resilient` | AI-Proof / Human-Trust | Courtroom credibility and investigative judgment are irreplaceable. |
| 7 | **Commercial Pilot** | Skilled Trades | **25** | `Highly Resilient` | AI-Proof / Human-Trust | Strict aviation safety regulations keep two pilots in command. |
| 8 | **Regulatory Analyst** | Finance & Law | **24** | `Highly Resilient` | Augmented (10x) | Legal accountability and interpretation cannot be delegated to AI. |
| 9 | **Cybersecurity Incident Responder** | Tech & AI | **24** | `Highly Resilient` | AI-Proof / Human-Trust | Live breach containment requires decisive human command. |
| 10 | **Clinical Psychologist** | Healthcare | **24** | `Highly Resilient` | AI-Proof / Human-Trust | Healing relies on genuine human presence and trust. |
| 11 | **AI Safety & Eval Engineer** | Tech & AI | **24** | `Highly Resilient` | AI-Proof / Human-Trust | Measuring failure modes of AI systems grows as AI scales. |
| 12 | **Corporate Lawyer** | Finance & Law | **24** | `Highly Resilient` | AI-Proof / Human-Trust | Bar licensing and legal liability keep lawyers essential. |
| 13 | **Registered Nurse** | Healthcare | **23** | `Highly Resilient` | AI-Proof / Human-Trust | Hands-on bedside care and empathy are fundamentally human. |
| 14 | **Physical Therapist** | Healthcare | **23** | `Highly Resilient` | AI-Proof / Human-Trust | Physical therapy requires tactile feedback and human encouragement. |
| 15 | **Risk & Fraud Strategist** | Finance & Law | **23** | `Highly Resilient` | Augmented (10x) | Fraud adapts constantly and needs sharp human judgment. |
<!-- CAREER_TABLE:END -->

---

## ⚠️ Highest Automation Risk — And Where to Pivot

<!-- CAREER_RISK:START -->
| Career | CRS | Risk Score | Recommended Pivot Paths | Key Skills to Learn |
| --- | --- | --- | --- | --- |
| **Data Entry Operator** | `-2` | 9/10 | Data Engineer, Operations Analyst, QA Automation Engineer | SQL, Python Basics, Data Hygiene |
| **Basic SEO Copywriter** | `-1` | 9/10 | UX Researcher, Technical Writer, Product Marketing Manager | Conversion Research, Product Messaging, Lifecycle Analytics |
| **Medical Billing Clerk** | `1` | 9/10 | Healthcare Revenue Analyst, Health Informatics Specialist, Compliance Officer | EHR Systems, Healthcare Compliance, Data Auditing |
| **Junior Content Writer** | `2` | 8/10 | UX Researcher, Brand Strategist, Technical Product Marketer | User Research, Positioning, Product Storytelling |
| **Social Media Coordinator** | `3` | 8/10 | Community Builder, Brand Strategist, Creator Partnerships Lead | Live Community Hosting, Video Storytelling, Event Marketing |
| **QA Manual Tester** | `4` | 8/10 | SDET / QA Automation Engineer, Product Operations, Data Analyst | Playwright/Pytest, API Testing, Release Reliability |
| **Helpdesk Tier-1 Technician** | `4` | 8/10 | DevOps / SRE Engineer, Cybersecurity Specialist, Cloud Support Engineer | Linux, Networking, Identity & Access Management |
| **Customer Support Agent** | `4` | 8/10 | Customer Success Manager, Solutions Engineer, Product Operations | Account Onboarding, Technical Troubleshooting, Stakeholder Empathy |
| **Tax Preparer** | `5` | 8/10 | Chartered Accountant, Wealth Advisor, Compliance Officer | Cross-Border Tax, Audit Defense, Estate Planning |
| **Bookkeeper** | `5` | 8/10 | Chartered Accountant, Financial Controller, Forensic Auditor | GAAP/IFRS, Cashflow Modeling, Tax Compliance |
<!-- CAREER_RISK:END -->

---

## 🚀 Run Locally (CLI & Portal)

Zero third-party packages are required for scoring, offline pivot advice, and the web portal:

```bash
git clone https://github.com/hemant2ai/New-Career.git
cd New-Career

# 1. Score all careers, export CSV/JSON, and refresh README tables
python career_scoring.py

# 2. Get a personalized pivot plan from the terminal (offline)
python career_advisor.py --from "Junior Content Writer"
python career_advisor.py --from "Data Entry Operator" --domain "Tech & AI"

# Optional: Enable Gemini AI 90-day roadmap
# pip install -r requirements.txt
# GEMINI_API_KEY=... python career_advisor.py --from "Customer Support Agent" --ai

# 3. Launch the interactive Career Quiz portal locally
python -m http.server 8000
```

---

## 🤝 Suggest a Career

Want to add a role or refine a score? Open a **[Suggest Career Issue](https://github.com/hemant2ai/New-Career/issues/new/choose)**!

⭐ **If this guide brought clarity to your 2026 career path, please star and share it.**
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
