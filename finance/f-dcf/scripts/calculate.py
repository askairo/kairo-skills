#!/usr/bin/env python3
"""Annual, end-of-year DCF with a perpetuity terminal value. No dependencies."""
import json
import math
import sys


def number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    return value


def calculate(data):
    flows = data["cash_flows"]
    if not isinstance(flows, list) or not flows:
        raise ValueError("cash_flows must be a nonempty annual list")
    flows = [number(v, "cash_flow") for v in flows]
    rate = number(data["discount_rate"], "discount_rate")
    growth = number(data["terminal_growth"], "terminal_growth")
    if rate <= -1 or growth <= -1 or rate <= growth:
        raise ValueError("require discount_rate > terminal_growth and both > -1")
    terminal_flow = number(data.get("terminal_cash_flow", flows[-1] * (1 + growth)), "terminal_cash_flow")
    if terminal_flow <= 0:
        raise ValueError("normalize terminal cash flow to a positive sustainable value first")
    adjustment = number(data.get("equity_adjustment", 0), "equity_adjustment")
    rows = [{"year": t, "cash_flow": cf, "present_value": cf / (1 + rate) ** t}
            for t, cf in enumerate(flows, 1)]
    explicit = sum(row["present_value"] for row in rows)
    terminal = terminal_flow / (rate - growth)
    terminal_pv = terminal / (1 + rate) ** len(flows)
    total = explicit + terminal_pv
    equity = total + adjustment
    result = {"convention": "annual_end_of_year", "years": rows,
              "explicit_present_value": explicit, "terminal_value": terminal,
              "terminal_present_value": terminal_pv, "cash_flow_value": total,
              "terminal_share_of_value": terminal_pv / total if total else None,
              "equity_adjustment": adjustment, "equity_value": equity}
    if "shares" in data:
        shares = number(data["shares"], "shares")
        if shares <= 0:
            raise ValueError("shares must be positive")
        result["value_per_share"] = equity / shares
    return result


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: calculate.py input.json")
    with open(sys.argv[1], encoding="utf-8") as source:
        result = calculate(json.load(source))
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, OverflowError) as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
