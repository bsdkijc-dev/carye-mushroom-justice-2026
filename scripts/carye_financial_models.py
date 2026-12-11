#!/usr/bin/env python3
"""
CARYE-SMCFBP-CBEYEEA v1.0 — Five Enterprise Financial Models
Zero-dependency Python 3 financial & sensitivity calculator.

Strict Data Integrity Rules:
1. Never fabricate market prices, yields, or operational results.
2. All default template inputs are explicitly tagged as 'TEMPLATE_PLACEHOLDER'
   and must be replaced with verified local survey/pilot data before decision use.
3. CSV exports use UTF-8, pure numeric values (no currency symbols or thousand
   separators), and empty cells for missing/unverified actuals.
"""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional


@dataclass
class EnterpriseModelInput:
    model_id: str
    enterprise_name: str
    data_status: str  # "TEMPLATE_PLACEHOLDER" | "FIELD_SURVEY_QUOTE" | "VERIFIED_ACTUAL"
    capex_donated_or_recycled_idr: Optional[float]
    capex_newly_purchased_idr: Optional[float]
    monthly_fixed_opex_idr: Optional[float]
    variable_cost_per_unit_idr: Optional[float]
    unit_label: str  # e.g., "kg_fresh", "baglog", "pack_100g"
    expected_monthly_units: Optional[float]
    selling_price_per_unit_idr: Optional[float]
    working_capital_months: float = 2.0


def evaluate_model(m: EnterpriseModelInput) -> Dict[str, Optional[float | str]]:
    """Compute unit economics, break-even, and cash flow without imputing missing values."""
    required = [
        m.capex_newly_purchased_idr,
        m.monthly_fixed_opex_idr,
        m.variable_cost_per_unit_idr,
        m.expected_monthly_units,
        m.selling_price_per_unit_idr,
    ]
    if any(v is None for v in required):
        return {
            "model_id": m.model_id,
            "enterprise_name": m.enterprise_name,
            "data_status": m.data_status,
            "unit_label": m.unit_label,
            "initial_cash_capex_idr": m.capex_newly_purchased_idr,
            "monthly_revenue_idr": None,
            "monthly_variable_cost_idr": None,
            "monthly_fixed_opex_idr": m.monthly_fixed_opex_idr,
            "gross_margin_idr": None,
            "gross_margin_pct": None,
            "net_operating_surplus_idr": None,
            "break_even_units_per_month": None,
            "working_capital_needed_idr": None,
            "payback_months": None,
        }

    capex = float(m.capex_newly_purchased_idr)
    fixed = float(m.monthly_fixed_opex_idr)
    var_unit = float(m.variable_cost_per_unit_idr)
    units = float(m.expected_monthly_units)
    price = float(m.selling_price_per_unit_idr)

    revenue = units * price
    var_total = units * var_unit
    gross_margin = revenue - var_total
    gross_margin_pct = (gross_margin / revenue * 100.0) if revenue > 0 else None
    net_surplus = gross_margin - fixed
    contrib_per_unit = price - var_unit
    break_even_units = (fixed / contrib_per_unit) if contrib_per_unit > 0 else None
    working_cap = (fixed + var_total) * m.working_capital_months
    payback_months = (capex / net_surplus) if (net_surplus is not None and net_surplus > 0) else None

    return {
        "model_id": m.model_id,
        "enterprise_name": m.enterprise_name,
        "data_status": m.data_status,
        "unit_label": m.unit_label,
        "initial_cash_capex_idr": round(capex, 2),
        "monthly_revenue_idr": round(revenue, 2),
        "monthly_variable_cost_idr": round(var_total, 2),
        "monthly_fixed_opex_idr": round(fixed, 2),
        "gross_margin_idr": round(gross_margin, 2),
        "gross_margin_pct": round(gross_margin_pct, 2) if gross_margin_pct is not None else None,
        "net_operating_surplus_idr": round(net_surplus, 2),
        "break_even_units_per_month": round(break_even_units, 2) if break_even_units is not None else None,
        "working_capital_needed_idr": round(working_cap, 2),
        "payback_months": round(payback_months, 2) if payback_months is not None else None,
    }


def sensitivity_grid(
    m: EnterpriseModelInput,
    deltas: tuple[float, ...] = (-0.20, -0.10, 0.0, 0.10, 0.20),
) -> List[Dict[str, Optional[float | str]]]:
    """Generate yield (volume) x price sensitivity scenarios."""
    rows: List[Dict[str, Optional[float | str]]] = []
    if (
        m.expected_monthly_units is None
        or m.selling_price_per_unit_idr is None
        or m.variable_cost_per_unit_idr is None
        or m.monthly_fixed_opex_idr is None
    ):
        return rows

    for y_delta in deltas:
        for p_delta in deltas:
            scenario = EnterpriseModelInput(
                model_id=m.model_id,
                enterprise_name=m.enterprise_name,
                data_status=m.data_status,
                capex_donated_or_recycled_idr=m.capex_donated_or_recycled_idr,
                capex_newly_purchased_idr=m.capex_newly_purchased_idr,
                monthly_fixed_opex_idr=m.monthly_fixed_opex_idr,
                variable_cost_per_unit_idr=m.variable_cost_per_unit_idr,
                unit_label=m.unit_label,
                expected_monthly_units=m.expected_monthly_units * (1.0 + y_delta),
                selling_price_per_unit_idr=m.selling_price_per_unit_idr * (1.0 + p_delta),
                working_capital_months=m.working_capital_months,
            )
            res = evaluate_model(scenario)
            rows.append(
                {
                    "model_id": m.model_id,
                    "yield_delta_pct": round(y_delta * 100.0, 1),
                    "price_delta_pct": round(p_delta * 100.0, 1),
                    "monthly_revenue_idr": res["monthly_revenue_idr"],
                    "net_operating_surplus_idr": res["net_operating_surplus_idr"],
                }
            )
    return rows


def default_blank_templates() -> List[EnterpriseModelInput]:
    """Return the 5 CARYE enterprise models with unpopulated (None) field inputs."""
    return [
        EnterpriseModelInput("M1", "Household Mushroom Micro-Enterprise", "TEMPLATE_PLACEHOLDER", None, None, None, None, "kg_fresh", None, None),
        EnterpriseModelInput("M2", "Youth-Owned Mushroom Production Cooperative", "TEMPLATE_PLACEHOLDER", None, None, None, None, "kg_fresh", None, None),
        EnterpriseModelInput("M3", "Agricultural Substrate Production Enterprise", "TEMPLATE_PLACEHOLDER", None, None, None, None, "baglog", None, None),
        EnterpriseModelInput("M4", "Mushroom Food-Processing Micro-Enterprise", "TEMPLATE_PLACEHOLDER", None, None, None, None, "pack_100g", None, None),
        EnterpriseModelInput("M5", "Integrated Rural Mushroom Circular-Bioeconomy Hub", "TEMPLATE_PLACEHOLDER", None, None, None, None, "kg_equiv", None, None),
    ]


def export_csv(rows: List[Dict[str, Optional[float | str]]], out_path: Path) -> None:
    if not rows:
        return
    fieldnames = list(rows[0].keys())
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            # Strict zero-imputation: None is written as empty string ""
            clean = {k: ("" if v is None else v) for k, v in row.items()}
            writer.writerow(clean)


def main() -> None:
    parser = argparse.ArgumentParser(description="CARYE Micro-Agent 70 Financial Model Calculator")
    parser.add_argument("--input-json", type=Path, help="Path to JSON array of EnterpriseModelInput records")
    parser.add_argument("--export-template-json", type=Path, help="Write blank JSON template for field entry")
    parser.add_argument("--out-csv", type=Path, help="Write evaluated summary CSV (UTF-8, pure numeric)")
    parser.add_argument("--sensitivity-csv", type=Path, help="Write yield x price sensitivity CSV")
    args = parser.parse_args()

    if args.export_template_json:
        templates = [asdict(t) for t in default_blank_templates()]
        args.export_template_json.write_text(json.dumps(templates, indent=2), encoding="utf-8")
        print(f"Wrote blank field-input template: {args.export_template_json}")
        return

    if args.input_json:
        raw = json.loads(args.input_json.read_text(encoding="utf-8"))
        models = [EnterpriseModelInput(**item) for item in raw]
    else:
        models = default_blank_templates()

    summaries = [evaluate_model(m) for m in models]
    for s in summaries:
        print(json.dumps(s, ensure_ascii=False))

    if args.out_csv:
        export_csv(summaries, args.out_csv)
        print(f"Exported summary CSV: {args.out_csv}")

    if args.sensitivity_csv:
        sens_rows: List[Dict[str, Optional[float | str]]] = []
        for m in models:
            sens_rows.extend(sensitivity_grid(m))
        export_csv(sens_rows, args.sensitivity_csv)
        print(f"Exported sensitivity CSV: {args.sensitivity_csv}")


if __name__ == "__main__":
    main()