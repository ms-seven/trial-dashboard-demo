#!/usr/bin/env python3
"""
Generate a self-contained, bilingual (EN / 中文) interactive HTML dashboard
from SYNTHETIC data.

从合成数据生成自包含的交互式双语 HTML 看板。

Run:  python3 generate_dashboard.py
Out:  dashboard.html   (single self-contained file, works offline)

Author: Ms. Seven (https://github.com/ms-seven)
License: MIT
"""

import os
from synthetic_data import generate

try:
    import plotly.graph_objects as go
    import plotly.io as pio
except ImportError:
    raise SystemExit("Plotly is required. Run: pip install -r requirements.txt")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "dashboard.html")

# Consistent dark theme matching the maintainer's personal site
BG = "#070b16"
CARD = "#0d1424"
TEXT = "#e8edf5"
MUTED = "#93a1b8"
GREEN = "#3fb950"
CYAN = "#39d0d8"
BLUE = "#58a6ff"
PURPLE = "#bc8cff"
AMBER = "#e3b341"
RED = "#f85149"
GRID = "rgba(255,255,255,0.07)"

# --------------------------------------------------------------------------
# Bilingual UI strings / 双语文案
# --------------------------------------------------------------------------
L = {
    "en": {
        "title": "Clinical Trial Operations Dashboard",
        "kicker": "📊 Portfolio Demo · Ms. Seven",
        "subtitle": "Synthetic Phase III trial monitoring view — enrolment, site performance, retention and data quality.",
        "synthetic": "⚠ 100% SYNTHETIC DATA — fictional subjects and sites, no real trial data",
        "built": "Built by",
        "datacut": "Data cut",
        "site": "Personal Site",
        "lang_tip": "Language / 语言",
        # KPI
        "k_enrol": "Enrolment", "k_enrol_sub": "% of target",
        "k_complete": "Visit Completion", "k_complete_sub": "EOS visits",
        "k_drop": "Dropout Rate", "k_drop_sub": "screen to EOS",
        "k_query": "Query Closure", "k_query_sub": "closed / raised",
        "k_data": "Data Completeness", "k_data_sub": "average",
        "k_dev": "Major Deviations", "k_dev_sub": "reported",
        # charts
        "c1_title": "Cumulative Enrolment — Actual vs Planned",
        "c1_x": "Study week", "c1_y": "Subjects",
        "c1_planned": "Planned", "c1_actual": "Actual",
        "c2_title": "Enrolment by Site", "c2_x": "Subjects",
        "c2_enrolled": "Enrolled", "c2_target": "Target",
        "c3_title": "Subject Funnel",
        "c4_title": "Visit Completion Rate by Visit", "c4_y": "%",
        "c4_thr": "90% threshold",
        "c5_title": "EDC Queries — Raised / Closed / Open",
        "c5_x": "Study week", "c5_y": "Queries",
        "c5_raised": "Raised", "c5_closed": "Closed", "c5_open": "Open backlog",
        # funnel stages
        "f_screened": "Screened", "f_eligible": "Eligible", "f_consented": "Consented",
        "f_randomised": "Randomised", "f_completed": "Completed",
        # visit names
        "v_Screening": "Screening", "v_Baseline": "Baseline", "v_Week 4": "Week 4",
        "v_Week 8": "Week 8", "v_Week 12": "Week 12", "v_Week 24": "Week 24", "v_EOS": "EOS",
    },
    "zh": {
        "title": "临床试验运营看板",
        "kicker": "📊 作品演示 · 77",
        "subtitle": "合成 III 期试验监控视图——入组、中心表现、受试者留存与数据质量。",
        "synthetic": "⚠ 100% 合成数据——虚构受试者与中心，不含真实试验数据",
        "built": "作者",
        "datacut": "数据截止",
        "site": "个人站点",
        "lang_tip": "Language / 语言",
        # KPI
        "k_enrol": "入组进度", "k_enrol_sub": "% 目标",
        "k_complete": "访视完成率", "k_complete_sub": "末次访视",
        "k_drop": "脱落率", "k_drop_sub": "筛选至结束",
        "k_query": "疑问关闭率", "k_query_sub": "关闭 / 提出",
        "k_data": "数据完整率", "k_data_sub": "平均",
        "k_dev": "重大偏离", "k_dev_sub": "已报告",
        # charts
        "c1_title": "累计入组——实际 vs 计划",
        "c1_x": "研究周", "c1_y": "受试者",
        "c1_planned": "计划", "c1_actual": "实际",
        "c2_title": "各中心入组情况", "c2_x": "受试者",
        "c2_enrolled": "已入组", "c2_target": "目标",
        "c3_title": "受试者筛选漏斗",
        "c4_title": "各访视完成率", "c4_y": "%",
        "c4_thr": "90% 阈值",
        "c5_title": "EDC 疑问——提出 / 关闭 / 未决",
        "c5_x": "研究周", "c5_y": "疑问数",
        "c5_raised": "提出", "c5_closed": "关闭", "c5_open": "未决积压",
        # funnel stages
        "f_screened": "筛选", "f_eligible": "符合", "f_consented": "知情同意",
        "f_randomised": "随机化", "f_completed": "完成",
        # visit names
        "v_Screening": "筛选", "v_Baseline": "基线", "v_Week 4": "第 4 周",
        "v_Week 8": "第 8 周", "v_Week 12": "第 12 周", "v_Week 24": "第 24 周", "v_EOS": "研究结束",
    },
}

FUNNEL_KEYS = ["f_screened", "f_eligible", "f_consented", "f_randomised", "f_completed"]


def base_layout(fig, height=340):
    fig.update_layout(
        paper_bgcolor=BG, plot_bgcolor=BG,
        font={"color": TEXT, "family": "-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif", "size": 13},
        height=height,
        margin={"l": 55, "r": 25, "t": 45, "b": 45},
        hoverlabel={"bgcolor": CARD, "font": {"color": TEXT}},
        legend={"orientation": "h", "y": 1.12, "x": 0},
    )
    fig.update_xaxes(gridcolor=GRID, zeroline=False, linecolor=GRID)
    fig.update_yaxes(gridcolor=GRID, zeroline=False, linecolor=GRID)
    return fig


def kpi_html(k, lang):
    s = L[lang]
    cards = [
        (s["k_enrol"], "%s / %s" % (k["enrolled"], k["target"]), "%s%% %s" % (k["enrolment_pct"], s["k_enrol_sub"]), GREEN),
        (s["k_complete"], "%s%%" % k["completion_pct"], s["k_complete_sub"], CYAN),
        (s["k_drop"], "%s%%" % k["dropout_pct"], s["k_drop_sub"], AMBER),
        (s["k_query"], "%s%%" % k["query_closure_pct"], s["k_query_sub"], BLUE),
        (s["k_data"], "%s%%" % k["data_completeness"], s["k_data_sub"], PURPLE),
        (s["k_dev"], str(k["major_deviations"]), s["k_dev_sub"], RED),
    ]
    out = []
    for label, value, sub, color in cards:
        out.append(
            '<div class="kpi"><div class="label">%s</div>'
            '<div class="value" style="background:linear-gradient(90deg,%s,%s);'
            '-webkit-background-clip:text;background-clip:text;color:transparent">%s</div>'
            '<div class="sub">%s</div></div>' % (label, color, CYAN, value, sub)
        )
    return "".join(out)


def build_charts(d, lang, embed_js=False):
    """Build the 5 chart divs for one language. Only the first embeds plotly.js."""
    s = L[lang]
    k = d["kpis"]
    charts = []

    # 1. Enrolment curve
    weeks = [w["week"] for w in d["weekly"]]
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=weeks, y=[w["planned"] for w in d["weekly"]],
                              name=s["c1_planned"], mode="lines",
                              line={"color": MUTED, "dash": "dash", "width": 2}))
    fig1.add_trace(go.Scatter(x=weeks, y=[w["actual"] for w in d["weekly"]],
                              name=s["c1_actual"], mode="lines+markers",
                              line={"color": GREEN, "width": 3},
                              fill="tozeroy", fillcolor="rgba(63,185,80,0.08)"))
    fig1.update_layout(title=s["c1_title"], xaxis_title=s["c1_x"], yaxis_title=s["c1_y"])
    fig1 = base_layout(fig1)
    charts.append(pio.to_html(fig1, full_html=False, include_plotlyjs=embed_js,
                              config={"displaylogo": False, "responsive": True}))

    # 2. Site performance
    sites = sorted(d["sites"], key=lambda x: x["enrolled"])
    fig2 = go.Figure()
    colors = [GREEN if x["enrolled"] >= x["target"] else AMBER for x in sites]
    fig2.add_trace(go.Bar(
        y=[x["site"] for x in sites], x=[x["enrolled"] for x in sites],
        orientation="h", marker={"color": colors}, name=s["c2_enrolled"],
        text=[x["enrolled"] for x in sites], textposition="outside",
    ))
    fig2.add_trace(go.Scatter(
        y=[x["site"] for x in sites], x=[x["target"] for x in sites],
        mode="markers", marker={"color": CYAN, "symbol": "diamond", "size": 9},
        name=s["c2_target"],
    ))
    fig2 = base_layout(fig2, height=440)
    fig2.update_layout(
        title={"text": s["c2_title"], "x": 0.5, "xanchor": "center", "y": 0.96},
        xaxis_title=s["c2_x"], barmode="overlay",
        legend={"orientation": "h", "y": -0.16, "x": 0.5, "xanchor": "center",
                "title": {"text": ""}},
        margin={"l": 70, "r": 25, "t": 60, "b": 75},
    )
    charts.append(pio.to_html(fig2, full_html=False, include_plotlyjs=False,
                              config={"displaylogo": False, "responsive": True}))

    # 3. Funnel
    f = d["funnel"]
    f_labels = [s[FUNNEL_KEYS[i]] for i in range(len(f))]
    fig3 = go.Figure(go.Funnel(
        y=f_labels, x=[x["n"] for x in f],
        textinfo="value+percent initial", textposition="inside",
        insidetextfont={"size": 13},
        marker={"color": [GREEN, CYAN, BLUE, PURPLE, AMBER]},
        connector={"line": {"color": GRID}},
    ))
    fig3.update_layout(title=s["c3_title"])
    fig3 = base_layout(fig3, height=400)
    fig3.update_layout(margin={"l": 80, "r": 30, "t": 45, "b": 40})
    charts.append(pio.to_html(fig3, full_html=False, include_plotlyjs=False,
                              config={"displaylogo": False, "responsive": True}))

    # 4. Visit completion
    v = d["visit_completion"]
    v_labels = [s.get("v_" + x["visit"], x["visit"]) for x in v]
    rates = [x["rate"] for x in v]
    fig4 = go.Figure()
    fig4.add_trace(go.Bar(
        x=v_labels, y=rates,
        marker={"color": [RED if r < 90 else CYAN for r in rates]},
        text=["%s%%" % r for r in rates], textposition="outside",
    ))
    fig4.add_hline(y=90, line={"color": AMBER, "dash": "dash", "width": 1.5},
                   annotation_text=s["c4_thr"], annotation_font_color=AMBER)
    fig4.update_layout(title=s["c4_title"], yaxis_title=s["c4_y"])
    fig4.update_yaxes(range=[75, 102])
    fig4 = base_layout(fig4)
    charts.append(pio.to_html(fig4, full_html=False, include_plotlyjs=False,
                              config={"displaylogo": False, "responsive": True}))

    # 5. Query trend
    q = d["queries"]
    qw = [x["week"] for x in q]
    fig5 = go.Figure()
    fig5.add_trace(go.Bar(x=qw, y=[x["raised"] for x in q], name=s["c5_raised"],
                          marker_color=AMBER, opacity=0.85))
    fig5.add_trace(go.Bar(x=qw, y=[x["closed"] for x in q], name=s["c5_closed"],
                          marker_color=GREEN, opacity=0.85))
    fig5.add_trace(go.Scatter(x=qw, y=[x["open"] for x in q], name=s["c5_open"],
                              mode="lines", line={"color": CYAN, "width": 2}))
    fig5.update_layout(title=s["c5_title"], barmode="group",
                       xaxis_title=s["c5_x"], yaxis_title=s["c5_y"])
    fig5 = base_layout(fig5)
    charts.append(pio.to_html(fig5, full_html=False, include_plotlyjs=False,
                              config={"displaylogo": False, "responsive": True}))

    return charts


def build():
    d = generate()
    k = d["kpis"]

    # Build both language variants; plotly.js embedded only in the EN set.
    charts_en = build_charts(d, "en", embed_js=True)
    charts_zh = build_charts(d, "zh", embed_js=False)
    kpis_en = kpi_html(k, "en")
    kpis_zh = kpi_html(k, "zh")
    se, sz = L["en"], L["zh"]

    def panel(lang, kpis, charts):
        return (
            '<div class="lang-panel" data-lang="%s" style="display:%s">'
            '<div class="kpis">%s</div>'
            '<div class="panel">%s</div>'
            '<div class="grid2"><div class="panel">%s</div><div class="panel">%s</div></div>'
            '<div class="grid2"><div class="panel">%s</div><div class="panel">%s</div></div>'
            '</div>'
        ) % (lang, "block" if lang == "en" else "none", kpis, *charts)

    panel_en = panel("en", kpis_en, charts_en)
    panel_zh = panel("zh", kpis_zh, charts_zh)

    html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Clinical Trial Operations Dashboard — Ms. Seven</title>
<style>
:root{--bg:#070b16;--card:#0d1424;--border:rgba(255,255,255,.09);--text:#e8edf5;--muted:#93a1b8;--green:#3fb950;--cyan:#39d0d8}
*{box-sizing:border-box;margin:0;padding:0}body{background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Roboto,sans-serif;line-height:1.6;-webkit-font-smoothing:antialiased}
.bg-grid{position:fixed;inset:0;z-index:-1;background-image:linear-gradient(rgba(255,255,255,.02) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.02) 1px,transparent 1px);background-size:44px 44px;mask-image:radial-gradient(ellipse at 50% 0%,#000,transparent 80%);-webkit-mask-image:radial-gradient(ellipse at 50% 0%,#000,transparent 80%)}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.lang-switch{position:fixed;top:14px;right:18px;z-index:100;display:flex;gap:2px;padding:3px;border-radius:100px;background:rgba(255,255,255,.06);border:1px solid var(--border);backdrop-filter:blur(12px)}
.lang-switch button{border:0;background:transparent;color:var(--muted);font-size:12px;font-weight:750;padding:6px 15px;border-radius:100px;cursor:pointer;transition:.25s}
.lang-switch button.active{background:linear-gradient(100deg,var(--green),var(--cyan));color:#04120a}
header{padding:56px 0 30px;text-align:center}
.kicker{display:inline-block;font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--cyan);border:1px solid rgba(57,208,216,.3);background:rgba(57,208,216,.07);padding:6px 14px;border-radius:100px}
header h1{font-size:clamp(30px,5vw,48px);font-weight:850;letter-spacing:-1px;margin-top:18px}
header h1 span{background:linear-gradient(100deg,var(--green),var(--cyan));-webkit-background-clip:text;background-clip:text;color:transparent}
header p{color:var(--muted);font-size:15px;max-width:660px;margin:12px auto 0}
.synthetic{display:inline-block;margin-top:14px;font-size:11px;color:var(--muted);border:1px dashed rgba(255,255,255,.2);padding:5px 12px;border-radius:6px}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:10px 0 30px}
@media(max-width:760px){.kpis{grid-template-columns:repeat(2,1fr)}}
.kpi{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:20px;transition:.25s}
.kpi:hover{border-color:var(--green);transform:translateY(-3px)}
.kpi .label{font-size:11px;letter-spacing:1px;text-transform:uppercase;color:var(--muted)}
.kpi .value{font-size:34px;font-weight:850;line-height:1.15;margin-top:8px}
.kpi .sub{font-size:12px;color:var(--muted);margin-top:4px}
.panel{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:18px;margin-bottom:20px;overflow:hidden}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:20px}
@media(max-width:900px){.grid2{grid-template-columns:1fr}}
footer{border-top:1px solid var(--border);padding:30px 0 50px;text-align:center;color:var(--muted);font-size:13px}
footer a{color:var(--green)}
</style></head><body>
<div class="bg-grid"></div>
<div class="lang-switch" role="group" aria-label="Language"><button type="button" data-lang="en" class="active" onclick="setLang('en')">EN</button><button type="button" data-lang="zh" onclick="setLang('zh')">中文</button></div>
<header><div class="wrap">
<span class="kicker" data-i18n="kicker">__KICKER_EN__</span>
<h1 data-i18n="title" data-i18n-html="1"><span>__TITLE_EN__</span></h1>
<p data-i18n="subtitle">__SUB_EN__</p>
<span class="synthetic" data-i18n="synthetic">__SYN_EN__</span>
</div></header>
<div class="wrap">
__PANEL_EN__
__PANEL_ZH__
</div>
<footer><div class="wrap"><span data-i18n="built">__BUILT_EN__</span> <a href="https://github.com/ms-seven">Ms. Seven</a> · <span data-i18n="datacut">__CUT_EN__</span>: __CUTOFF__ · <a href="https://ms-seven.github.io" data-i18n="site">__SITE_EN__</a></div></footer>
<script>
var D={
 en:{title:'<span>__TITLE_EN__</span>',kicker:'__KICKER_EN__',subtitle:'__SUB_EN__',synthetic:'__SYN_EN__',built:'__BUILT_EN__',datacut:'__CUT_EN__',site:'__SITE_EN__'},
 zh:{title:'<span>__TITLE_ZH__</span>',kicker:'__KICKER_ZH__',subtitle:'__SUB_ZH__',synthetic:'__SYN_ZH__',built:'__BUILT_ZH__',datacut:'__CUT_ZH__',site:'__SITE_ZH__'}
};
function setLang(l){
 if(l!=='en'&&l!=='zh')l='en';
 localStorage.setItem('dash-lang',l);
 document.documentElement.setAttribute('lang',l==='zh'?'zh-CN':'en');
 document.querySelectorAll('.lang-switch button').forEach(function(b){b.classList.toggle('active',b.getAttribute('data-lang')===l)});
 document.querySelectorAll('.lang-panel').forEach(function(p){p.style.display=(p.getAttribute('data-lang')===l)?'block':'none'});
 var d=D[l];
 document.querySelectorAll('[data-i18n]').forEach(function(el){var key=el.getAttribute('data-i18n');if(d[key]!==undefined){if(el.getAttribute('data-i18n-html')==='1')el.innerHTML=d[key];else el.textContent=d[key]}});
 // Plotly 图表在隐藏状态下宽度计算异常，切换到中文后触发 resize
 setTimeout(function(){window.dispatchEvent(new Event('resize'))},60);
}
setLang(localStorage.getItem('dash-lang')||'en');
</script>
</body></html>"""

    repl = {
        "__KICKER_EN__": se["kicker"], "__KICKER_ZH__": sz["kicker"],
        "__TITLE_EN__": se["title"], "__TITLE_ZH__": sz["title"],
        "__SUB_EN__": se["subtitle"], "__SUB_ZH__": sz["subtitle"],
        "__SYN_EN__": se["synthetic"], "__SYN_ZH__": sz["synthetic"],
        "__BUILT_EN__": se["built"], "__BUILT_ZH__": sz["built"],
        "__CUT_EN__": "Data cut", "__CUT_ZH__": "数据截止",
        "__SITE_EN__": se["site"], "__SITE_ZH__": sz["site"],
        "__PANEL_EN__": panel_en, "__PANEL_ZH__": panel_zh,
        "__CUTOFF__": k["data_cutoff"],
    }
    for key, val in repl.items():
        html = html.replace(key, val)

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html)

    print("Dashboard generated: %s" % OUT)
    print("  Bilingual: EN / 中文 | Study: SYN-001 | Sites: %d | Enrolled: %d/%d (%s%%)"
          % (k["sites_active"], k["enrolled"], k["target"], k["enrolment_pct"]))
    print("  Charts: 5 x 2 languages | Synthetic data, seed=20261129")
    return OUT


if __name__ == "__main__":
    build()
