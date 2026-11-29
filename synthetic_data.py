"""
Deterministic synthetic data generator for the trial operations dashboard.

IMPORTANT: Every value here is fabricated for portfolio demonstration.
No real subject, patient, site, sponsor, or trial data is used or implied.
A fixed random seed makes the output reproducible.

Author: Ms. Seven (https://github.com/ms-seven)
License: MIT
"""

import random
from datetime import date, timedelta

SEED = 20261129
N_SITES = 12
TARGET_ENROLMENT = 420
STUDY_START = date(2025, 9, 1)
WEEKS = 40


def generate():
    rnd = random.Random(SEED)

    # ---- site master ----
    sites = []
    for i in range(1, N_SITES + 1):
        sites.append({
            "site": "Site %02d" % i,
            "target": TARGET_ENROLMENT // N_SITES + (1 if i <= TARGET_ENROLMENT % N_SITES else 0),
        })

    # ---- enrolment per site (some over, some under target) ----
    for s in sites:
        s["enrolled"] = max(0, int(s["target"] * rnd.uniform(0.62, 1.24)))

    total_enrolled = sum(s["enrolled"] for s in sites)

    # ---- weekly cumulative enrolment curve (actual vs planned) ----
    weekly = []
    planned_per_week = TARGET_ENROLMENT / WEEKS
    cum_planned = 0
    cum_actual = 0
    for w in range(1, WEEKS + 1):
        cum_planned += planned_per_week
        # actual grows with noise, finishes near total_enrolled
        weekly_target = total_enrolled / WEEKS
        cum_actual += weekly_target * rnd.uniform(0.6, 1.4)
        cum_actual = min(cum_actual, total_enrolled)
        weekly.append({
            "week": w,
            "date": (STUDY_START + timedelta(weeks=w)).isoformat(),
            "planned": round(cum_planned, 1),
            "actual": round(cum_actual, 1),
        })
    # pin final point to the real total
    weekly[-1]["actual"] = total_enrolled

    # ---- screening funnel ----
    screened = int(total_enrolled * rnd.uniform(1.35, 1.55))
    eligible = int(screened * rnd.uniform(0.78, 0.88))
    consented = int(eligible * rnd.uniform(0.92, 0.97))
    randomised = total_enrolled
    completed = int(randomised * rnd.uniform(0.86, 0.94))
    funnel = [
        {"stage": "Screened", "n": screened},
        {"stage": "Eligible", "n": eligible},
        {"stage": "Consented", "n": consented},
        {"stage": "Randomised", "n": randomised},
        {"stage": "Completed", "n": completed},
    ]

    # ---- visit completion by visit ----
    visits = ["Screening", "Baseline", "Week 4", "Week 8", "Week 12", "Week 24", "EOS"]
    visit_completion = []
    base = 99.0
    for v in visits:
        base -= rnd.uniform(0.2, 1.6)
        visit_completion.append({"visit": v, "rate": round(max(base, 82), 1)})

    # ---- EDC queries raised vs closed over time ----
    queries = []
    open_backlog = 0
    for w in range(1, WEEKS + 1):
        raised = rnd.randint(8, 26)
        close_rate = rnd.uniform(0.75, 1.05)
        closed = int(raised * close_rate) + (open_backlog if open_backlog > 0 else 0)
        open_backlog = max(0, open_backlog + raised - closed)
        queries.append({
            "week": w,
            "raised": raised,
            "closed": min(closed, raised + (open_backlog or 0)),
            "open": rnd.randint(3, 22),
        })

    # ---- KPI summary ----
    kpis = {
        "enrolled": total_enrolled,
        "target": TARGET_ENROLMENT,
        "enrolment_pct": round(total_enrolled / TARGET_ENROLMENT * 100, 1),
        "completion_pct": round(completed / randomised * 100, 1),
        "dropout_pct": round((1 - completed / randomised) * 100, 1),
        "query_closure_pct": round(
            sum(q["closed"] for q in queries) / max(1, sum(q["raised"] for q in queries)) * 100, 1),
        "data_completeness": round(rnd.uniform(96, 99), 1),
        "major_deviations": rnd.randint(0, 3),
        "sites_active": N_SITES,
        "data_cutoff": "2026-06-30",
    }

    return {
        "kpis": kpis,
        "sites": sites,
        "weekly": weekly,
        "funnel": funnel,
        "visit_completion": visit_completion,
        "queries": queries,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(generate(), indent=2)[:1500])
