# CARYE Micro-Agent 70 — Rural Youth Mushroom & Circular Bioeconomy Toolkit (2026)

Open-source operational toolkit and empirical targeting registry for **CARYE-SMCFBP-CBEYEEA v1.0** (Community Affordable Rural Youth Agricultural Sustainable Mushroom Cultivation, Fungi-Based Food Production, Circular Bioeconomy & Rural Enterprise Employment Agent).

## Repository Structure

- `docs/carye_micro_agent_70_master_toolkit.md` — Complete 16-deliverable framework covering Workstreams A–J, Indonesian compliance pathways (NIB/OSS-RBA, SPP-IRT, BPOM, Halal Self-Declare), 90-day roadmap, MEL indicators, and risk register.
- `docs/carye_phase1_rice_affordability_targeting.md` — Empirical Phase 1 targeting report derived from the 38-province and 514-kabupaten/kota Indonesia Rice Affordability 2026 observatory (`bsdkijc-dev/people-first-ai-observatory`).
- `docs/carye_phase2_sragen_pilot_plan.md` — Phase 2 pilot implementation blueprint for Kabupaten Sragen, Jawa Tengah.
- `data/carye_priority_kabupaten_targeting_2026.csv` — Top-30 priority rural *kabupaten* ranked by 4-person household rice affordability ratio and structural risk tier (UTF-8, pure numeric, zero-imputation).
- `scripts/carye_financial_models.py` — Zero-dependency Python 3 calculator for the 5 CARYE enterprise financial models with break-even and yield/price sensitivity exports.
- `index.html` — Static GitHub Pages documentation portal.
- `kaggle/dataset-metadata.json` — Kaggle dataset publication manifest (`judicialcollege/carye-mushroom-justice-2026`).

## Quick Start

```bash
python3 scripts/carye_financial_models.py --export-template-json field_inputs.json
# Populate field_inputs.json with verified local survey quotes, then run:
python3 scripts/carye_financial_models.py --input-json field_inputs.json --out-csv summary.csv --sensitivity-csv sensitivity.csv
```

## License

Open Knowledge Commons — Documentation under CC0-1.0 / CC BY-SA 4.0; Python tooling under MIT.
