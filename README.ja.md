[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0% から 1.536694% へ：同じ IEC 60794 光ケーブル捻回計算器が、4 組のパラメータで描いた急峻なしきい値の階段

[![Domain](https://img.shields.io/badge/domain-Long-tail-Lookup-Tables-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-LT-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**ケーブル外径が 14.806 mm から 50.324 mm に増えると、ファイバひずみは 13.6 倍に。それでも 2 番目の段は「安全」と判定された。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Long-tail Lookup Tables / 长尾查表 (`LT`) |
| サブカテゴリ | Cable & Electrical Tables / 电缆与电气查表 (`LT-03`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-02815` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 再現可能な 4 組のパラメータで、ファイバひずみは 0%、0.112633%、0.850491%、1.536694%。しきい値インデックス 2（critical）に到達したのは後半 2 組のみで、前半 2 組は safe のままです。

### 本レポートで回答するよくある質問

- **「warning 臨界域」のケースが safe と判定されるのはなぜですか？**
- **0.850491% と 1.536694% の 2 組に共通する点は？**
- **「範囲外 BLOCK 境界」のケースを設計にそのまま使えますか？**
- **この 4 組の差はファイバ半径比だけが原因だと証明できますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e5-optical_fiber_passive-04-005--lt-3910` | — |
| `lt-03-013--lt-1137` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[IEC 60794 光ファイバケーブルねじりひずみ計算機 · GYTA53 層撚り型二重シース直埋ケーブル](https://www.supercalculator.top/ja/calc/e5-optical_fiber_passive-04-005--lt-3910)** — `LT-3910` / `e5-optical_fiber_passive-04-005--lt-3910`
  - 入力パラメータ: cable_od (mm), gauge_length (m), twist_angle (deg), twist_cycles (cycle), fiber_excess_length (%), fiber_radius_ratio (ratio), twist_mode (-), test_temperature (°C)
  - 出力結果: fiber_strain_pct (%), core_shear_strain_pct (%), twist_gradient_deg_per_m (deg/m), cumulative_twist_angle_deg (deg), fiber_slack_pct (%), safety_margin_pct (%)
  - 準拠規格: `EXT5-IEC60794` · ソース: `src/e5-optical_fiber_passive-04-005--lt-3910.js`, `src/e5-optical_fiber_passive-04-005--lt-3910.py`
- **[BV 2.5mm² 銅芯線・管路充填率検証](https://www.supercalculator.top/ja/calc/lt-03-013--lt-1137)** — `LT-1137` / `lt-03-013--lt-1137`
  - 入力パラメータ: wire_od_mm (mm), conduit_id_mm (mm), wire_count (pcs), fill_limit_pct (%)
  - 出力結果: fill_ratio_pct (%), total_wire_area_mm2 (mm²), conduit_area_mm2 (mm²), single_wire_area_mm2 (mm²), remaining_area_mm2 (mm²), max_wire_count (pcs), id_od_ratio (-), fill_margin_pct (%)
  - 準拠規格: `AUTH-LT-GB50217` · ソース: `src/lt-03-013--lt-1137.js`, `src/lt-03-013--lt-1137.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/iec-60794-gyta53-twist-strain-threshold-4-cases](https://www.supercalculator.top/ja/insights/iec-60794-gyta53-twist-strain-threshold-4-cases)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e5-optical_fiber_passive-04-005--lt-3910.js"); console.log(calculate({"cable_od":14,"gauge_length":2,"twist_angle":180,"twist_cycles":10,"fiber_excess_length":0.4,"fiber_radius_ratio":0.42,"twist_mode":"bidirectional","test_temperature":20}, {"cable_od":"mm","gauge_length":"m","twist_angle":"deg","twist_cycles":"cycle","fiber_excess_length":"%","fiber_radius_ratio":"ratio","test_temperature":"°C"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e5-optical_fiber_passive-04-005--lt-3910.py'); print(m['calculate']({'cable_od': 14, 'gauge_length': 2, 'twist_angle': 180, 'twist_cycles': 10, 'fiber_excess_length': 0.4, 'fiber_radius_ratio': 0.42, 'twist_mode': 'bidirectional', 'test_temperature': 20}, {'cable_od': 'mm', 'gauge_length': 'm', 'twist_angle': 'deg', 'twist_cycles': 'cycle', 'fiber_excess_length': '%', 'fiber_radius_ratio': 'ratio', 'test_temperature': '°C'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
