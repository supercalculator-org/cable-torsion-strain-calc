[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# De 0 % à 1,536694 % : un même calculateur de torsion IEC 60794, quatre jeux de paramètres, un escalier de seuils très raide

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Le diamètre extérieur passe de 14,806 mm à 50,324 mm et la déformation de la fibre est multipliée par 13,6 — pourtant le deuxième palier reste jugé « sûr ».**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| Sous-catégorie | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-02815` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Sur quatre jeux de paramètres reproductibles, la déformation de la fibre vaut 0 %, 0,112633 %, 0,850491 % et 1,536694 %. Seuls les deux derniers déclenchent l'indice de seuil 2 (critical) ; les deux premiers restent en safe.

### Questions traitées dans le rapport complet

- **Pourquoi le cas « warning » est-il malgré tout renvoyé comme safe ?**
- **Qu'ont en commun les cas à 0,850491 % et 1,536694 % ?**
- **Le cas « hors plage BLOCK » peut-il servir directement en conception ?**
- **Ces quatre cas prouvent-ils que le rapport de rayon est le seul facteur ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `e5-optical_fiber_passive-04-005--lt-3910` | — |
| `lt-03-013--lt-1137` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Calculateur de contrainte de torsion IEC 60794 — Câble enterré GYTA53 à double gaine toronné](https://www.supercalculator.top/fr/calc/e5-optical_fiber_passive-04-005--lt-3910)** — `LT-3910` / `e5-optical_fiber_passive-04-005--lt-3910`
  - Entrées: cable_od (mm), gauge_length (m), twist_angle (deg), twist_cycles (cycle), fiber_excess_length (%), fiber_radius_ratio (ratio), twist_mode (-), test_temperature (°C)
  - Sorties: fiber_strain_pct (%), core_shear_strain_pct (%), twist_gradient_deg_per_m (deg/m), cumulative_twist_angle_deg (deg), fiber_slack_pct (%), safety_margin_pct (%)
  - Référence normative: `EXT5-IEC60794` · Source: `src/e5-optical_fiber_passive-04-005--lt-3910.js`, `src/e5-optical_fiber_passive-04-005--lt-3910.py`
- **[Fil cuivre BV 2,5mm² · Taux de remplissage de conduit](https://www.supercalculator.top/fr/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - Entrées: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - Sorties: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - Référence normative: `AUTH-LT-GB50217` · Source: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/iec-60794-gyta53-twist-strain-threshold-4-cases](https://www.supercalculator.top/fr/insights/iec-60794-gyta53-twist-strain-threshold-4-cases)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/e5-optical_fiber_passive-04-005--lt-3910.js"); console.log(calculate({"cable_od":14,"gauge_length":2,"twist_angle":180,"twist_cycles":10,"fiber_excess_length":0.4,"fiber_radius_ratio":0.42,"twist_mode":"bidirectional","test_temperature":20}, {"cable_od":"mm","gauge_length":"m","twist_angle":"deg","twist_cycles":"cycle","fiber_excess_length":"%","fiber_radius_ratio":"ratio","test_temperature":"°C"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/e5-optical_fiber_passive-04-005--lt-3910.py'); print(m['calculate']({'cable_od': 14, 'gauge_length': 2, 'twist_angle': 180, 'twist_cycles': 10, 'fiber_excess_length': 0.4, 'fiber_radius_ratio': 0.42, 'twist_mode': 'bidirectional', 'test_temperature': 20}, {'cable_od': 'mm', 'gauge_length': 'm', 'twist_angle': 'deg', 'twist_cycles': 'cycle', 'fiber_excess_length': '%', 'fiber_radius_ratio': 'ratio', 'test_temperature': '°C'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
