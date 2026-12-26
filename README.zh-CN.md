[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0% 到 1.536694%：同一台 IEC 60794 光缆扭转计算器，四组参数跑出一条陡峭的阈值阶梯

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**光缆外径从 14.806 mm 加到 50.324 mm，光纤应变翻了 13.6 倍——而中间那一档，系统仍然判它「安全」。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| 二级子类 | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-02815` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 四组可复现参数下，光纤应变依次为 0%、0.112633%、0.850491%、1.536694%；只有后两组触发第 3 档阈值（critical），前两组均停留在 safe。

### 完整报告中的高频问题

- **为什么「warning 临界区」这一组的状态仍然是 safe？**
- **0.850491% 和 1.536694% 这两组有什么共同点？**
- **「越界 BLOCK 边界」这一组可以直接用于工程设计吗？**
- **这四组差异能证明光纤半径比是唯一影响因素吗？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
| --- | --- | --- | ---: | --- | --- |
| `e5-optical_fiber_passive-04-005--lt-3910` | `cable_od` | number | 14 | mm | mm, cm, m, in |
| `e5-optical_fiber_passive-04-005--lt-3910` | `gauge_length` | number | 2 | m | m, mm, cm, in |
| `e5-optical_fiber_passive-04-005--lt-3910` | `twist_angle` | number | 180 | deg | deg, rad |
| `e5-optical_fiber_passive-04-005--lt-3910` | `twist_cycles` | number | 10 | cycle | cycle |
| `e5-optical_fiber_passive-04-005--lt-3910` | `fiber_excess_length` | number | 0.4 | % | %, ‰ |
| `e5-optical_fiber_passive-04-005--lt-3910` | `fiber_radius_ratio` | number | 0.42 | ratio | ratio |
| `e5-optical_fiber_passive-04-005--lt-3910` | `twist_mode` | select | bidirectional | - | - |
| `e5-optical_fiber_passive-04-005--lt-3910` | `test_temperature` | number | 20 | °C | °C |
| `lt-03-013--lt-1137` | `wire_od_mm` | number | 4 | mm | mm, cm, m, in |
| `lt-03-013--lt-1137` | `conduit_id_mm` | number | 15.8 | mm | mm, cm, m, in |
| `lt-03-013--lt-1137` | `wire_count` | number | 3 | pcs | pcs |
| `lt-03-013--lt-1137` | `fill_limit_pct` | number | 40 | % | % |

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
| --- | --- | --- | ---: | :---: |
| `e5-optical_fiber_passive-04-005--lt-3910` | `fiber_strain_pct` | % | 3 | ✓ |
| `e5-optical_fiber_passive-04-005--lt-3910` | `core_shear_strain_pct` | % | 3 |  |
| `e5-optical_fiber_passive-04-005--lt-3910` | `twist_gradient_deg_per_m` | deg/m | 3 |  |
| `e5-optical_fiber_passive-04-005--lt-3910` | `cumulative_twist_angle_deg` | deg | 1 |  |
| `e5-optical_fiber_passive-04-005--lt-3910` | `fiber_slack_pct` | % | 3 |  |
| `e5-optical_fiber_passive-04-005--lt-3910` | `safety_margin_pct` | % | 2 |  |
| `lt-03-013--lt-1137` | `fill_ratio_pct` | % | 3 | ✓ |
| `lt-03-013--lt-1137` | `total_wire_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `conduit_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `single_wire_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `remaining_area_mm2` | mm² | 4 |  |
| `lt-03-013--lt-1137` | `max_wire_count` | pcs | 0 |  |
| `lt-03-013--lt-1137` | `id_od_ratio` | - | 3 |  |
| `lt-03-013--lt-1137` | `fill_margin_pct` | % | 3 |  |

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `e5-optical_fiber_passive-04-005--lt-3910` | — |
| `lt-03-013--lt-1137` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[IEC 60794 光缆扭转应变计算器 · GYTA53 层绞式双护套直埋光缆](https://www.supercalculator.top/zh-cn/calc/e5-optical_fiber_passive-04-005--lt-3910)** — `LT-3910` / `e5-optical_fiber_passive-04-005--lt-3910`
  - 输入参数: cable_od (mm), gauge_length (m), twist_angle (deg), twist_cycles (cycle), fiber_excess_length (%), fiber_radius_ratio (ratio), twist_mode (-), test_temperature (°C)
  - 输出结果: fiber_strain_pct (%), core_shear_strain_pct (%), twist_gradient_deg_per_m (deg/m), cumulative_twist_angle_deg (deg), fiber_slack_pct (%), safety_margin_pct (%)
  - 标准依据: `EXT5-IEC60794` · 源码: `src/e5-optical_fiber_passive-04-005--lt-3910.js`, `src/e5-optical_fiber_passive-04-005--lt-3910.py`
- **[BV 2.5mm² 铜芯线 · 穿管填充率校核](https://www.supercalculator.top/zh-cn/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - 输入参数: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - 输出结果: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - 标准依据: `AUTH-LT-GB50217` · 源码: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## 仓库结构

```text
0-to-1-536694-one-iec-60794-cable-twist-calculator-four-parameter-sets-steep/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/iec-60794-gyta53-twist-strain-threshold-4-cases](https://www.supercalculator.top/zh-cn/insights/iec-60794-gyta53-twist-strain-threshold-4-cases)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e5-optical_fiber_passive-04-005--lt-3910.js"); console.log(calculate({"cable_od":14,"gauge_length":2,"twist_angle":180,"twist_cycles":10,"fiber_excess_length":0.4,"fiber_radius_ratio":0.42,"twist_mode":"bidirectional","test_temperature":20}, {"cable_od":"mm","gauge_length":"m","twist_angle":"deg","twist_cycles":"cycle","fiber_excess_length":"%","fiber_radius_ratio":"ratio","test_temperature":"°C"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/e5-optical_fiber_passive-04-005--lt-3910.py'); print(m['calculate']({'cable_od': 14, 'gauge_length': 2, 'twist_angle': 180, 'twist_cycles': 10, 'fiber_excess_length': 0.4, 'fiber_radius_ratio': 0.42, 'twist_mode': 'bidirectional', 'test_temperature': 20}, {'cable_od': 'mm', 'gauge_length': 'm', 'twist_angle': 'deg', 'twist_cycles': 'cycle', 'fiber_excess_length': '%', 'fiber_radius_ratio': 'ratio', 'test_temperature': '°C'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
