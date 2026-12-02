#!/usr/bin/env python3
"""Static equity or enterprise cash-adjusted multiples; no data acquisition."""
import json
import math
import sys


def finite(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{label} must be a finite number")
    return value


def calculate(data):
    mode = data.get("mode", "equity")
    cap = finite(data["market_cap"], "market_cap")
    cash = finite(data["excess_financial_assets"], "excess_financial_assets")
    if cap <= 0 or cash < 0:
        raise ValueError("market_cap must be positive; excess_financial_assets must be nonnegative")
    result = {"mode": mode, "market_cap": cap, "excess_financial_assets": cash,
              "interpretation": "static unchanged annual earning power; not a distribution promise"}
    if mode == "equity":
        if any(k in data for k in ("financing_debt", "other_claims", "normalized_fcff")):
            raise ValueError("equity mode cannot mix enterprise inputs; model repayment adjustments first")
        cost = cap - cash
        denominators = {k: finite(data[k], k) for k in (
            "normalized_net_income_ex_asset_returns", "normalized_fcfe_ex_asset_returns") if k in data}
    elif mode == "enterprise":
        if any(k in data for k in ("normalized_net_income_ex_asset_returns", "normalized_fcfe_ex_asset_returns")):
            raise ValueError("enterprise mode requires FCFF, not equity earnings or FCFE")
        debt = finite(data["financing_debt"], "financing_debt")
        claims = finite(data["other_claims"], "other_claims")
        if debt < 0 or claims < 0:
            raise ValueError("financing_debt and other_claims must be nonnegative")
        cost = cap + debt + claims - cash
        result.update(financing_debt=debt, other_claims=claims)
        denominators = {"normalized_fcff": finite(data["normalized_fcff"], "normalized_fcff")}
    else:
        raise ValueError("mode must be equity or enterprise")
    if not denominators:
        raise ValueError("at least one matching annual earnings or cash flow input is required")
    result["adjusted_cost"] = cost
    result["metrics"] = {}
    for key, annual in denominators.items():
        valid = cost > 0 and annual > 0
        result["metrics"][key] = {"annual_amount": annual,
            "years_equivalent": cost / annual if valid else None,
            "adjusted_yield": annual / cost if valid else None,
            "status": "positive_static_multiple" if valid else (
                "nonpositive_cost_requires_asset_and_claims_review" if cost <= 0 else "nonpositive_annual_amount_no_finite_payback")}
    return result


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: metrics.py input.json")
        with open(sys.argv[1], encoding="utf-8") as source:
            output = calculate(json.load(source))
        print(json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError, OverflowError) as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
