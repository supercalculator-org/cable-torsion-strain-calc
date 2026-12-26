**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0% to 1.536694%: One IEC 60794 Cable Twist Calculator, Four Parameter Sets, One Steep Threshold Ladder

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**Cable OD climbs from 14.806 mm to 50.324 mm and fiber strain multiplies 13.6× — yet the second rung is still flagged safe.**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| Sub-category | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| Calculators | 2 |
| Article ID | `TRD-02815` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> Across four reproducible parameter sets, fiber strain reads 0%, 0.112633%, 0.850491% and 1.536694%. Only the last two trigger threshold index 2 (critical); the first two stay safe.

### Questions answered in the full report

- **Why is the "warning" case still reported as safe?**
- **What do the 0.850491% and 1.536694% cases have in common?**
- **Can the out-of-range BLOCK edge case be used directly in design?**
- **Do these four cases prove the fiber radius ratio is the only driver?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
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

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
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

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `e5-optical_fiber_passive-04-005--lt-3910` | — |
| `lt-03-013--lt-1137` | — |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[IEC 60794 Cable Torsion Strain Calculator — GYTA53 Stranded Double-Sheath Buried Cable](https://www.supercalculator.top/calc/e5-optical_fiber_passive-04-005--lt-3910)** — `LT-3910` / `e5-optical_fiber_passive-04-005--lt-3910`
  - Inputs: cable_od (mm), gauge_length (m), twist_angle (deg), twist_cycles (cycle), fiber_excess_length (%), fiber_radius_ratio (ratio), twist_mode (-), test_temperature (°C)
  - Outputs: fiber_strain_pct (%), core_shear_strain_pct (%), twist_gradient_deg_per_m (deg/m), cumulative_twist_angle_deg (deg), fiber_slack_pct (%), safety_margin_pct (%)
  - Standard ref: `EXT5-IEC60794` · Source: `src/e5-optical_fiber_passive-04-005--lt-3910.js`, `src/e5-optical_fiber_passive-04-005--lt-3910.py`
- **[BV 2.5mm² Copper Wire · Conduit Fill Ratio Check](https://www.supercalculator.top/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - Inputs: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - Outputs: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - Standard ref: `AUTH-LT-GB50217` · Source: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## Repository layout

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

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/iec-60794-gyta53-twist-strain-threshold-4-cases](https://www.supercalculator.top/insights/iec-60794-gyta53-twist-strain-threshold-4-cases)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/e5-optical_fiber_passive-04-005--lt-3910.js"); console.log(calculate({"cable_od":14,"gauge_length":2,"twist_angle":180,"twist_cycles":10,"fiber_excess_length":0.4,"fiber_radius_ratio":0.42,"twist_mode":"bidirectional","test_temperature":20}, {"cable_od":"mm","gauge_length":"m","twist_angle":"deg","twist_cycles":"cycle","fiber_excess_length":"%","fiber_radius_ratio":"ratio","test_temperature":"°C"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/e5-optical_fiber_passive-04-005--lt-3910.py'); print(m['calculate']({'cable_od': 14, 'gauge_length': 2, 'twist_angle': 180, 'twist_cycles': 10, 'fiber_excess_length': 0.4, 'fiber_radius_ratio': 0.42, 'twist_mode': 'bidirectional', 'test_temperature': 20}, {'cable_od': 'mm', 'gauge_length': 'm', 'twist_angle': 'deg', 'twist_cycles': 'cycle', 'fiber_excess_length': '%', 'fiber_radius_ratio': 'ratio', 'test_temperature': '°C'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.
