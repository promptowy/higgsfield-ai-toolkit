#!/usr/bin/env python3
"""Zero-dependency CLI calculator for Higgsfield AI credit costs & real USD per clip."""
import argparse
import json
import pathlib

DATA_PATH = pathlib.Path(__file__).resolve().parent.parent / "data" / "pricing.json"


def load_data():
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def main():
    data = load_data()
    plans = {p["plan"].lower().replace(" ", "-"): p for p in data["individual_plans"] if p["credits"] > 0}
    models = {m["id"]: m for m in data["model_credits_5s"]}

    ap = argparse.ArgumentParser(description="Calculate real USD cost per Higgsfield clip/image.")
    ap.add_argument("--plan", choices=list(plans.keys()), default="plus", help="Subscription tier")
    ap.add_argument("--billing", choices=["regular-monthly", "annual", "first-month"], default="regular-monthly")
    ap.add_argument("--model", choices=list(models.keys()), help="Specific model id (omit to print full table)")
    ap.add_argument("--clips", type=int, default=20, help="Number of 5s clips/images")
    ap.add_argument("--reroll", type=float, default=2.0, help="Average attempts per usable shot (default 2.0)")
    args = ap.parse_args()

    p = plans[args.plan]
    price_key = {
        "regular-monthly": "regular_monthly_usd",
        "annual": "annual_monthly_usd",
        "first-month": "first_month_usd",
    }[args.billing]
    monthly_usd = p[price_key]
    usd_per_credit = monthly_usd / p["credits"]

    print(f"Higgsfield Pricing Snapshot: {data['official_last_updated']} (source: {data['source']})")
    print(f"Plan: {p['plan']} ({p['credits']} cr/mo) | Billing: {args.billing} (${monthly_usd}/mo) | ${usd_per_credit:.4f}/credit")
    print("-" * 86)

    selected = [models[args.model]] if args.model else list(models.values())
    print(f"{'Model':34s} | {'Cr/unit':>7s} | {'$/unit':>7s} | {'Units/mo':>8s} | {f'{args.clips}x (reroll {args.reroll}x)':>18s}")
    print("-" * 86)
    for m in selected:
        cr = m["credits"]
        unit_usd = cr * usd_per_credit
        units_mo = int(p["credits"] // cr)
        total_cr = cr * args.clips * args.reroll
        total_usd = total_cr * usd_per_credit
        print(f"{m['name']:34s} | {cr:7.2f} | ${unit_usd:6.2f} | {units_mo:8d} | {total_cr:6.0f} cr (${total_usd:6.2f})")


if __name__ == "__main__":
    main()
