<div align="center">

<a href="https://github.com/ms-seven/trial-dashboard-demo/blob/main/README_CN.md"><img src="https://img.shields.io/badge/中文-Chinese-e74c3c?style=for-the-badge" alt="中文" /></a>
<a href="https://github.com/ms-seven/trial-dashboard-demo/blob/main/README.md"><img src="https://img.shields.io/badge/EN-English-2ea043?style=for-the-badge" alt="English" /></a>

# Clinical Trial Operations Dashboard

> An interactive, fully synthetic, **bilingual (EN / 中文)** trial-operations dashboard built with Python + Plotly. Enrolment, site performance, retention and data quality — the metrics a CRC supervisor actually watches.

[![License: MIT](https://img.shields.io/badge/License-MIT-2ea043?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](#requirements)
[![Data: 100% synthetic](https://img.shields.io/badge/Data-100%25%20synthetic-blue?style=flat-square)](#synthetic-data-notice)

**[▶ View the live dashboard](https://ms-seven.github.io/trial-dashboard-demo/dashboard.html)** — toggle EN / 中文 in the top-right corner.

</div>

---

## What it shows

A single-page interactive dashboard for a fictional multi-center Phase III trial (12 sites, 420 subjects). Six views — **all labels, titles and chart text switch between EN and 中文**:

| Panel | Metric | Why it matters |
| :--- | :--- | :--- |
| **KPI cards** | Enrolment, completion, dropout, query closure, completeness, deviations | At-a-glance trial health |
| **Enrolment curve** | Actual vs planned cumulative enrolment over time | Spot a lagging site early |
| **Site performance** | Bar chart of enrolment by site, coloured vs target | Allocation decisions |
| **Enrolment funnel** | Screened → eligible → consented → randomised → completed | Where subjects drop out |
| **Visit completion** | Completion rate by visit | Identify the visit that loses people |
| **Data quality** | EDC queries raised vs closed over time | Workload and cleanliness trend |

All charts are interactive: hover for values, toggle series, zoom. Language preference persists via `localStorage`.

---

## Quick start

```bash
pip install -r requirements.txt
python3 generate_dashboard.py
# opens → dashboard.html (a single self-contained, bilingual HTML file)
```

No server needed — the generated HTML embeds plotly.js once and all data, works fully offline. The language toggle switches two pre-rendered chart sets without re-plotting, so it is instant.

---

## Project structure

```
trial-dashboard-demo/
├── README.md
├── README_CN.md               # 中文版
├── generate_dashboard.py      # generates the bilingual dashboard
├── synthetic_data.py          # deterministic synthetic data generator
├── requirements.txt
├── dashboard.html             # generated output (self-contained, committed)
└── LICENSE
```

---

## Synthetic data notice

**Every number on this dashboard is generated, not observed.** `synthetic_data.py` uses a fixed random seed to produce reproducible fictional data for 12 sites and 420 subjects. There is:

- ❌ No real subject, patient, or personal information
- ❌ No sponsor, CRO, or study data
- ❌ No identifiable site names (sites are "Site 01" … "Site 12")

This is a **portfolio demonstration of analytical capability**, not a report on any real trial. The structure mirrors what a CRC supervisor monitors, but the values are invented.

---

## Why I built this

As a CRC supervisor, I live in these numbers — not as abstract KPIs, but as signals. A site slipping behind enrolment, a visit where completion drops, a query backlog growing before lock. The point of this project is to show that I can turn operational intuition into a clear, reproducible view — and that I understand which metrics actually drive decisions.

---

## Requirements

- Python 3.8+
- `plotly` (see requirements.txt)

---

## Built by

**Ms. Seven** — CRC Supervisor, 10+ years in multi-center trials, GCP compliance and data integrity.

- GitHub: [@ms-seven](https://github.com/ms-seven)
- Site: [ms-seven.github.io](https://ms-seven.github.io)
- Related: [Clinical Research Glossary](https://github.com/ms-seven/clinical-trial-glossary) · [Visit Window Calculator](https://github.com/ms-seven/visit-window-calculator)

---

## License

MIT
