<div align="center">

<a href="https://github.com/ms-seven/trial-dashboard-demo/blob/main/README.md"><img src="https://img.shields.io/badge/EN-English-2ea043?style=for-the-badge" alt="English" /></a>
<a href="https://github.com/ms-seven/trial-dashboard-demo/blob/main/README_CN.md"><img src="https://img.shields.io/badge/中文-Chinese-e74c3c?style=for-the-badge" alt="中文" /></a>

# 临床试验运营看板

> 用 Python + Plotly 构建的交互式、**双语（EN / 中文）**、全合成数据的试验运营看板。涵盖入组、中心表现、受试者留存与数据质量——CRC 主管真正关注的指标。

[![License: MIT](https://img.shields.io/badge/License-MIT-2ea043?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](#环境要求)
[![Data: 100% synthetic](https://img.shields.io/badge/Data-100%25%20synthetic-blue?style=flat-square)](#合成数据说明)

**[▶ 查看在线看板](https://ms-seven.github.io/trial-dashboard-demo/dashboard.html)**——右上角可切换 EN / 中文。

</div>

---

## 展示内容

一个虚构多中心 III 期试验（12 中心、420 例受试者）的单页交互式看板。六个视图——**所有标签、标题与图表文字均可在中英文间切换**：

| 面板 | 指标 | 价值 |
| :--- | :--- | :--- |
| **KPI 卡片** | 入组、完成率、脱落率、疑问关闭率、完整率、偏离 | 一眼掌握试验健康度 |
| **入组曲线** | 累计实际 vs 计划入组随时间变化 | 及早发现落后中心 |
| **中心表现** | 各中心入组柱状图，对比目标着色 | 支持资源分配决策 |
| **入组漏斗** | 筛选 → 符合 → 知情同意 → 随机化 → 完成 | 定位受试者流失环节 |
| **访视完成率** | 各访视完成率 | 找出掉人的访视点 |
| **数据质量** | EDC 疑问提出 vs 关闭随时间变化 | 工作量与整洁度趋势 |

所有图表可交互：悬停查看数值、切换系列、缩放。语言偏好通过 `localStorage` 持久化。

---

## 快速开始

```bash
pip install -r requirements.txt
python3 generate_dashboard.py
# 生成 → dashboard.html（单文件、自包含、双语 HTML）
```

无需服务器——生成的 HTML 只内嵌一次 plotly.js 及全部数据，完全离线可用。语言切换在两套预渲染图表间切换，无需重新绘图，瞬时完成。

---

## 目录结构

```
trial-dashboard-demo/
├── README.md
├── README_CN.md               # 本文件
├── generate_dashboard.py      # 生成双语看板
├── synthetic_data.py          # 确定性合成数据生成器
├── requirements.txt
├── dashboard.html             # 生成产物（自包含，已提交）
└── LICENSE
```

---

## 合成数据说明

**看板上的每个数字都是生成的，而非观测所得。** `synthetic_data.py` 使用固定随机种子，为 12 个中心和 420 例受试者生成可复现的虚构数据。其中：

- ❌ 无真实受试者、患者或个人隐私信息
- ❌ 无申办方、CRO 或试验数据
- ❌ 无可识别的中心名称（中心为 "Site 01" … "Site 12"）

这是**分析能力的作品演示**，不是任何真实试验的报告。结构模拟 CRC 主管的监控内容，但数值均为虚构。

---

## 为什么做这个

作为 CRC 主管，我生活在数字里——不是抽象的 KPI，而是信号：某中心入组落后、某访视完成率下降、锁库前疑问积压增长。这个项目的意义在于展示我能把运营直觉转化为清晰、可复现的视图，并理解哪些指标真正驱动决策。

---

## 环境要求

- Python 3.8+
- `plotly`（见 requirements.txt）

---

## 作者

**77（Ms. Seven）**——CRC 主管，10+ 年多中心试验、GCP 合规与数据完整性经验。

- GitHub: [@ms-seven](https://github.com/ms-seven)
- 个人站点: [ms-seven.github.io](https://ms-seven.github.io)
- 相关项目: [临床试验术语表](https://github.com/ms-seven/clinical-trial-glossary) · [访视窗口计算器](https://github.com/ms-seven/visit-window-calculator)

---

## 许可

MIT
