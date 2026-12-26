[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0% 到 1.536694%：同一臺 IEC 60794 光纜扭轉計算器，四組引數跑出一條陡峭的閾值階梯

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**光纜外徑從 14.806 mm 加到 50.324 mm，光纖應變翻了 13.6 倍——而中間那一檔，系統仍然判它「安全」。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| 二級子類 | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-02815` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 四組可復現引數下，光纖應變依次為 0%、0.112633%、0.850491%、1.536694%；只有後兩組觸發第 3 檔閾值（critical），前兩組均停留在 safe。

### 完整報告中的高頻問題

- **為什麼「warning 臨界區」這一組的狀態仍然是 safe？**
- **0.850491% 和 1.536694% 這兩組有什麼共同點？**
- **「越界 BLOCK 邊界」這一組可以直接用於工程設計嗎？**
- **這四組差異能證明光纖半徑比是唯一影響因素嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e5-optical_fiber_passive-04-005--lt-3910` | — |
| `lt-03-013--lt-1137` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[IEC 60794 光纜扭轉應變計算器 · GYTA53 層絞式雙護套直埋光纜](https://www.supercalculator.top/zh-tw/calc/e5-optical_fiber_passive-04-005--lt-3910)** — `LT-3910` / `e5-optical_fiber_passive-04-005--lt-3910`
  - 輸入參數: cable_od (mm), gauge_length (m), twist_angle (deg), twist_cycles (cycle), fiber_excess_length (%), fiber_radius_ratio (ratio), twist_mode (-), test_temperature (°C)
  - 輸出結果: fiber_strain_pct (%), core_shear_strain_pct (%), twist_gradient_deg_per_m (deg/m), cumulative_twist_angle_deg (deg), fiber_slack_pct (%), safety_margin_pct (%)
  - 標準依據: `EXT5-IEC60794` · 原始碼: `src/e5-optical_fiber_passive-04-005--lt-3910.js`, `src/e5-optical_fiber_passive-04-005--lt-3910.py`
- **[BV 2.5mm² 銅芯線 · 穿管填充率校核](https://www.supercalculator.top/zh-tw/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - 輸入參數: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - 輸出結果: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - 標準依據: `AUTH-LT-GB50217` · 原始碼: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/iec-60794-gyta53-twist-strain-threshold-4-cases](https://www.supercalculator.top/zh-tw/insights/iec-60794-gyta53-twist-strain-threshold-4-cases)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e5-optical_fiber_passive-04-005--lt-3910.js"); console.log(calculate({"cable_od":14,"gauge_length":2,"twist_angle":180,"twist_cycles":10,"fiber_excess_length":0.4,"fiber_radius_ratio":0.42,"twist_mode":"bidirectional","test_temperature":20}, {"cable_od":"mm","gauge_length":"m","twist_angle":"deg","twist_cycles":"cycle","fiber_excess_length":"%","fiber_radius_ratio":"ratio","test_temperature":"°C"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e5-optical_fiber_passive-04-005--lt-3910.py'); print(m['calculate']({'cable_od': 14, 'gauge_length': 2, 'twist_angle': 180, 'twist_cycles': 10, 'fiber_excess_length': 0.4, 'fiber_radius_ratio': 0.42, 'twist_mode': 'bidirectional', 'test_temperature': 20}, {'cable_od': 'mm', 'gauge_length': 'm', 'twist_angle': 'deg', 'twist_cycles': 'cycle', 'fiber_excess_length': '%', 'fiber_radius_ratio': 'ratio', 'test_temperature': '°C'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
