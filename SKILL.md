---
name: 0-to-1-536694-one-iec-60794-cable-twist-calculator-four-parameter-sets-steep
description: 'Data comparison report: 0% to 1.536694%: One IEC 60794 Cable Twist Calculator, Four Parameter Sets, One Steep Threshold Ladder. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0% to 1.536694%: One IEC 60794 Cable Twist Calculator, Four Parameter Sets, One Steep Threshold Ladder'
  - 'IEC 60794'
  - 'GYTA53 cable'
  - 'cable twist test'
  - 'fiber strain'
  - 'twist angle'
  - 'e5-optical_fiber_passive-04-005--lt-3910'
  - 'lt-03-013--lt-1137'
---

# 0% to 1.536694%: One IEC 60794 Cable Twist Calculator, Four Parameter Sets, One Steep Threshold Ladder

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Cable OD climbs from 14.806 mm to 50.324 mm and fiber strain multiplies 13.6× — yet the second rung is still flagged safe.

Domain: **Long-tail Lookup Tables / 长尾查表** (`LT`), sub-category `LT-03` (Cable & Electrical Tables). Article `TRD-02815`, key `iec-60794-gyta53-twist-strain-threshold-4-cases`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `LT-3910` — IEC 60794 Cable Torsion Strain Calculator — GYTA53 Stranded Double-Sheath Buried Cable

- Slug: `e5-optical_fiber_passive-04-005--lt-3910` · Site: https://www.supercalculator.top/calc/e5-optical_fiber_passive-04-005--lt-3910 · Standard: `EXT5-IEC60794`
- Source: `src/e5-optical_fiber_passive-04-005--lt-3910.js` / `src/e5-optical_fiber_passive-04-005--lt-3910.py`
- Inputs:
  - `cable_od` (number, default `14`, unit `mm`, allowed: mm / cm / m / in)
  - `gauge_length` (number, default `2`, unit `m`, allowed: m / mm / cm / in)
  - `twist_angle` (number, default `180`, unit `deg`, allowed: deg / rad)
  - `twist_cycles` (number, default `10`, unit `cycle`, allowed: cycle)
  - `fiber_excess_length` (number, default `0.4`, unit `%`, allowed: % / ‰)
  - `fiber_radius_ratio` (number, default `0.42`, unit `ratio`, allowed: ratio)
  - `twist_mode` (select, default `bidirectional`, unit `-`, allowed: -)
  - `test_temperature` (number, default `20`, unit `°C`, allowed: °C)
- Outputs:
  - `fiber_strain_pct` (unit `%`, precision 3, PRIMARY)
  - `core_shear_strain_pct` (unit `%`, precision 3)
  - `twist_gradient_deg_per_m` (unit `deg/m`, precision 3)
  - `cumulative_twist_angle_deg` (unit `deg`, precision 1)
  - `fiber_slack_pct` (unit `%`, precision 3)
  - `safety_margin_pct` (unit `%`, precision 2)

### `LT-1137` — BV 2.5mm² Copper Wire · Conduit Fill Ratio Check

- Slug: `lt-03-013--lt-1137` · Site: https://www.supercalculator.top/calc/lt-03-013--lt-1137 · Standard: `AUTH-LT-GB50217`
- Source: `src/lt-03-013--lt-1137.js` / `src/lt-03-013--lt-1137.py`
- Inputs:
  - `wire_od_mm` (number, default `4`, unit `mm`, allowed: mm / cm / m / in)
  - `conduit_id_mm` (number, default `15.8`, unit `mm`, allowed: mm / cm / m / in)
  - `wire_count` (number, default `3`, unit `pcs`, allowed: pcs)
  - `fill_limit_pct` (number, default `40`, unit `%`, allowed: %)
- Outputs:
  - `fill_ratio_pct` (unit `%`, precision 3, PRIMARY)
  - `total_wire_area_mm2` (unit `mm²`, precision 4)
  - `conduit_area_mm2` (unit `mm²`, precision 4)
  - `single_wire_area_mm2` (unit `mm²`, precision 4)
  - `remaining_area_mm2` (unit `mm²`, precision 4)
  - `max_wire_count` (unit `pcs`, precision 0)
  - `id_od_ratio` (unit `-`, precision 3)
  - `fill_margin_pct` (unit `%`, precision 3)

## When to use

- Answering quantitative questions in Long-tail Lookup Tables / Cable & Electrical Tables, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e5-optical_fiber_passive-04-005--lt-3910.js"); console.log(calculate({"cable_od":14,"gauge_length":2,"twist_angle":180,"twist_cycles":10,"fiber_excess_length":0.4,"fiber_radius_ratio":0.42,"twist_mode":"bidirectional","test_temperature":20}, {"cable_od":"mm","gauge_length":"m","twist_angle":"deg","twist_cycles":"cycle","fiber_excess_length":"%","fiber_radius_ratio":"ratio","test_temperature":"°C"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e5-optical_fiber_passive-04-005--lt-3910.py'); print(m['calculate']({'cable_od': 14, 'gauge_length': 2, 'twist_angle': 180, 'twist_cycles': 10, 'fiber_excess_length': 0.4, 'fiber_radius_ratio': 0.42, 'twist_mode': 'bidirectional', 'test_temperature': 20}, {'cable_od': 'mm', 'gauge_length': 'm', 'twist_angle': 'deg', 'twist_cycles': 'cycle', 'fiber_excess_length': '%', 'fiber_radius_ratio': 'ratio', 'test_temperature': '°C'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/iec-60794-gyta53-twist-strain-threshold-4-cases
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
