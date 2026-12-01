#!/usr/bin/env python3
"""
Financial Metrics Calculator for Real Estate Investment Analysis

Calculates:
- Gross & Net Rental Yield
- Capital Appreciation (CAGR)
- Total Investment Return (Conservative/Base/Optimistic scenarios)
- NPV, IRR, Cash-on-Cash Return
- Multi-horizon projections (3, 5, 10 years)

Usage:
    python calculate_metrics.py --price 12000000 --rent 35000 --expenses 177000 \
        --stamp-duty 600000 --registration 120000 --brokerage 142000 --renovation 1500000 \
        --holding-years 5 --exit-cost 594000 --expected-resale 17200000 \
        --scenarios conservative,base,optimistic --horizons 3,5,10
"""

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
from math import pow


@dataclass
class AcquisitionCosts:
    price: float
    stamp_duty: float = 0
    registration: float = 0
    brokerage: float = 0
    renovation: float = 0
    legal_fees: float = 0
    gst: float = 0
    other: float = 0

    @property
    def total(self) -> float:
        return (self.price + self.stamp_duty + self.registration +
                self.brokerage + self.renovation + self.legal_fees +
                self.gst + self.other)


@dataclass
class OperatingExpenses:
    maintenance: float = 0
    property_tax: float = 0
    insurance: float = 0
    management_fee: float = 0
    vacancy_allowance: float = 0
    society_charges: float = 0
    other: float = 0

    @property
    def total(self) -> float:
        return (self.maintenance + self.property_tax + self.insurance +
                self.management_fee + self.vacancy_allowance +
                self.society_charges + self.other)


@dataclass
class ScenarioParams:
    name: str
    price_growth: float      # Annual %
    rent_growth: float       # Annual %
    expense_growth: float    # Annual %
    vacancy_rate: float      # % of annual rent
    resale_discount: float   # % below market at exit


DEFAULT_SCENARIOS = {
    "conservative": ScenarioParams(
        name="Conservative",
        price_growth=0.04,
        rent_growth=0.025,
        expense_growth=0.07,
        vacancy_rate=0.15,
        resale_discount=0.12
    ),
    "base": ScenarioParams(
        name="Base",
        price_growth=0.075,
        rent_growth=0.05,
        expense_growth=0.05,
        vacancy_rate=0.10,
        resale_discount=0.06
    ),
    "optimistic": ScenarioParams(
        name="Optimistic",
        price_growth=0.11,
        rent_growth=0.08,
        expense_growth=0.03,
        vacancy_rate=0.04,
        resale_discount=0.02
    ),
}


def calculate_gross_yield(annual_rent: float, acquisition_cost: float) -> float:
    """Gross Rental Yield = (Annual Rent / Acquisition Cost) * 100"""
    if acquisition_cost <= 0:
        return 0.0
    return (annual_rent / acquisition_cost) * 100


def calculate_net_yield(annual_rent: float, annual_opex: float, total_acquisition_cost: float) -> float:
    """Net Rental Yield = ((Annual Rent - Annual OpEx) / Total Acquisition Cost) * 100"""
    if total_acquisition_cost <= 0:
        return 0.0
    return ((annual_rent - annual_opex) / total_acquisition_cost) * 100


def calculate_cagr(start_value: float, end_value: float, years: float) -> float:
    """Compound Annual Growth Rate"""
    if start_value <= 0 or years <= 0:
        return 0.0
    return (pow(end_value / start_value, 1.0 / years) - 1) * 100


def calculate_npv(cash_flows: List[float], discount_rate: float) -> float:
    """Net Present Value"""
    npv = 0.0
    for t, cf in enumerate(cash_flows):
        npv += cf / pow(1 + discount_rate, t)
    return npv


def calculate_irr(cash_flows: List[float], guess: float = 0.1, max_iter: int = 100, tol: float = 1e-6) -> Optional[float]:
    """Internal Rate of Return using Newton-Raphson"""
    # Initial bracket
    r = guess
    for _ in range(max_iter):
        npv = 0.0
        d_npv = 0.0
        for t, cf in enumerate(cash_flows):
            factor = pow(1 + r, t)
            npv += cf / factor
            d_npv += -t * cf / (factor * (1 + r))
        if abs(npv) < tol:
            return r * 100
        if d_npv == 0:
            break
        r = r - npv / d_npv
        if r < -0.99 or r > 10:  # Bounds
            break
    return None


def project_cash_flows(
    acquisition: AcquisitionCosts,
    monthly_rent: float,
    opex: OperatingExpenses,
    scenario: ScenarioParams,
    holding_years: int,
    exit_cost: float,
    expected_resale: float,
    discount_rate: float = 0.08
) -> Dict:
    """Project cash flows for a scenario over holding period"""

    annual_rent = monthly_rent * 12
    total_acquisition = acquisition.total

    cash_flows = [-total_acquisition]  # Year 0: negative outflow

    # Year 1 to holding_years
    cumulative_rent = 0
    cumulative_opex = 0

    for year in range(1, holding_years + 1):
        # Rent with growth
        rent = annual_rent * pow(1 + scenario.rent_growth, year - 1)

        # Vacancy adjustment
        effective_rent = rent * (1 - scenario.vacancy_rate)

        # OpEx with growth
        opex_year = opex.total * pow(1 + scenario.expense_growth, year - 1)

        # Net cash flow for the year
        net_cf = effective_rent - opex_year
        cumulative_rent += effective_rent
        cumulative_opex += opex_year

        if year == holding_years:
            # Exit year: add net resale proceeds
            resale_net = expected_resale * (1 - scenario.resale_discount) - exit_cost
            net_cf += resale_net

        cash_flows.append(net_cf)

    # Calculate metrics
    total_invested = total_acquisition
    total_return = sum(cash_flows)
    absolute_profit = total_return
    cagr = calculate_cagr(total_invested, total_invested + absolute_profit, holding_years)
    npv = calculate_npv(cash_flows, discount_rate)
    irr = calculate_irr(cash_flows)

    # Cash-on-cash return (annual average)
    avg_annual_cf = (cumulative_rent - cumulative_opex) / holding_years if holding_years > 0 else 0
    cash_on_cash = (avg_annual_cf / total_invested) * 100 if total_invested > 0 else 0

    return {
        "cash_flows": cash_flows,
        "total_invested": total_invested,
        "cumulative_rent": cumulative_rent,
        "cumulative_opex": cumulative_opex,
        "absolute_profit": absolute_profit,
        "total_return_pct": (absolute_profit / total_invested) * 100 if total_invested > 0 else 0,
        "cagr": cagr,
        "npv": npv,
        "irr": irr,
        "cash_on_cash": cash_on_cash,
        "avg_annual_net_rent": avg_annual_cf,
        "resale_net_proceeds": expected_resale * (1 - scenario.resale_discount) - exit_cost if holding_years > 0 else 0,
    }


def run_analysis(args) -> Dict:
    acquisition = AcquisitionCosts(
        price=args.price,
        stamp_duty=args.stamp_duty,
        registration=args.registration,
        brokerage=args.brokerage,
        renovation=args.renovation,
        legal_fees=args.legal_fees,
        gst=args.gst,
        other=args.other_costs
    )

    opex = OperatingExpenses(
        maintenance=args.maintenance,
        property_tax=args.property_tax,
        insurance=args.insurance,
        management_fee=args.management_fee,
        vacancy_allowance=args.vacancy_allowance,
        society_charges=args.society_charges,
        other=args.other_opex
    )

    scenarios_to_run = args.scenarios if args.scenarios else ["conservative", "base", "optimistic"]
    horizons = args.horizons if args.horizons else [3, 5, 10]

    results = {
        "inputs": {
            "acquisition": asdict(acquisition),
            "total_acquisition_cost": acquisition.total,
            "monthly_rent": args.rent,
            "annual_rent": args.rent * 12,
            "operating_expenses": asdict(opex),
            "annual_opex": opex.total,
            "holding_years": args.holding_years,
            "exit_cost": args.exit_cost,
            "expected_resale": args.expected_resale,
            "discount_rate": args.discount_rate,
        },
        "current_metrics": {
            "gross_yield": calculate_gross_yield(args.rent * 12, acquisition.price),
            "net_yield": calculate_net_yield(args.rent * 12, opex.total, acquisition.total),
            "cap_rate": calculate_net_yield(args.rent * 12, opex.total, args.price),  # On property value only
        },
        "scenarios": {},
    }

    for scenario_name in scenarios_to_run:
        if scenario_name not in DEFAULT_SCENARIOS:
            print(f"Warning: Unknown scenario '{scenario_name}', skipping", file=sys.stderr)
            continue

        scenario = DEFAULT_SCENARIOS[scenario_name]
        results["scenarios"][scenario_name] = {}

        for horizon in horizons:
            projection = project_cash_flows(
                acquisition=acquisition,
                monthly_rent=args.rent,
                opex=opex,
                scenario=scenario,
                holding_years=horizon,
                exit_cost=args.exit_cost,
                expected_resale=args.expected_resale,
                discount_rate=args.discount_rate
            )
            results["scenarios"][scenario_name][f"{horizon}yr"] = projection

    return results


def format_output(results: Dict, args) -> str:
    """Format results as human-readable text"""
    lines = []
    i = results["inputs"]
    m = results["current_metrics"]

    lines.append("=" * 60)
    lines.append("REAL ESTATE INVESTMENT ANALYSIS")
    lines.append("=" * 60)

    lines.append("\n📊 ACQUISITION COSTS")
    lines.append(f"  Property Price:           ₹{i['acquisition']['price']:>15,.0f}")
    lines.append(f"  Stamp Duty:               ₹{i['acquisition']['stamp_duty']:>15,.0f}")
    lines.append(f"  Registration:             ₹{i['acquisition']['registration']:>15,.0f}")
    lines.append(f"  Brokerage:                ₹{i['acquisition']['brokerage']:>15,.0f}")
    lines.append(f"  Renovation:               ₹{i['acquisition']['renovation']:>15,.0f}")
    lines.append(f"  Legal Fees:               ₹{i['acquisition']['legal_fees']:>15,.0f}")
    lines.append(f"  GST:                      ₹{i['acquisition']['gst']:>15,.0f}")
    lines.append(f"  Other Costs:              ₹{i['acquisition']['other']:>15,.0f}")
    lines.append(f"  ─────────────────────────────────────────")
    lines.append(f"  TOTAL ACQUISITION COST:   ₹{i['total_acquisition_cost']:>15,.0f}")

    lines.append("\n🏠 RENTAL INCOME & EXPENSES (Annual)")
    lines.append(f"  Monthly Rent:             ₹{i['monthly_rent']:>15,.0f}")
    lines.append(f"  Annual Rent:              ₹{i['annual_rent']:>15,.0f}")
    lines.append(f"  Maintenance:              ₹{i['operating_expenses']['maintenance']:>15,.0f}")
    lines.append(f"  Property Tax:             ₹{i['operating_expenses']['property_tax']:>15,.0f}")
    lines.append(f"  Insurance:                ₹{i['operating_expenses']['insurance']:>15,.0f}")
    lines.append(f"  Management Fee:           ₹{i['operating_expenses']['management_fee']:>15,.0f}")
    lines.append(f"  Vacancy Allowance:        ₹{i['operating_expenses']['vacancy_allowance']:>15,.0f}")
    lines.append(f"  Society Charges:          ₹{i['operating_expenses']['society_charges']:>15,.0f}")
    lines.append(f"  Other OpEx:               ₹{i['operating_expenses']['other']:>15,.0f}")
    lines.append(f"  ─────────────────────────────────────────")
    lines.append(f"  TOTAL ANNUAL OPEX:        ₹{i['annual_opex']:>15,.0f}")

    lines.append("\n📈 CURRENT YIELDS")
    lines.append(f"  Gross Rental Yield:       {m['gross_yield']:>6.2f}%  (on property price)")
    lines.append(f"  Net Rental Yield:         {m['net_yield']:>6.2f}%  (on total acquisition cost)")
    lines.append(f"  Cap Rate (on price):      {m['cap_rate']:>6.2f}%")

    lines.append("\n" + "=" * 60)
    lines.append("SCENARIO ANALYSIS")
    lines.append("=" * 60)

    for scenario_name, horizons in results["scenarios"].items():
        scenario = DEFAULT_SCENARIOS[scenario_name]
        lines.append(f"\n📋 {scenario.name} Scenario")
        lines.append(f"   Price Growth: {scenario.price_growth*100:.1f}%/yr | Rent Growth: {scenario.rent_growth*100:.1f}%/yr | OpEx Growth: {scenario.expense_growth*100:.1f}%/yr")
        lines.append(f"   Vacancy: {scenario.vacancy_rate*100:.0f}% | Resale Discount: {scenario.resale_discount*100:.0f}%")

        for horizon_key, proj in horizons.items():
            lines.append(f"\n   📅 {horizon_key} Horizon:")
            lines.append(f"      Total Invested:        ₹{proj['total_invested']:>15,.0f}")
            lines.append(f"      Cumulative Net Rent:   ₹{proj['cumulative_rent'] - proj['cumulative_opex']:>15,.0f}")
            lines.append(f"      Net Resale Proceeds:   ₹{proj['resale_net_proceeds']:>15,.0f}")
            lines.append(f"      Absolute Profit:       ₹{proj['absolute_profit']:>15,.0f}")
            lines.append(f"      Total Return:          {proj['total_return_pct']:>6.1f}%")
            lines.append(f"      CAGR:                  {proj['cagr']:>6.2f}%")
            lines.append(f"      NPV (@{args.discount_rate*100:.0f}%):           ₹{proj['npv']:>15,.0f}")
            irr_str = f"{proj['irr']:.2f}%" if proj['irr'] is not None else "N/A"
            lines.append(f"      IRR:                   {irr_str:>10}")
            lines.append(f"      Cash-on-Cash (avg):    {proj['cash_on_cash']:>6.2f}%")

    lines.append("\n" + "=" * 60)
    lines.append("ASSUMPTIONS")
    lines.append("=" * 60)
    lines.append(f"  Holding Period: {args.holding_years} years (analyzed at {', '.join(f'{h}yr' for h in args.horizons)})")
    lines.append(f"  Exit Cost: ₹{args.exit_cost:,.0f}")
    lines.append(f"  Expected Resale: ₹{args.expected_resale:,.0f}")
    lines.append(f"  Discount Rate: {args.discount_rate*100:.1f}%")
    lines.append(f"  LTCG Tax: 20% with indexation (or 12.5% without) for holding >24 months")
    lines.append(f"  Stamp Duty: Per state; included in acquisition cost")
    lines.append("\n⚠️  PROJECTIONS ARE ESTIMATES. ACTUAL RETURNS WILL VARY.")
    lines.append("   This analysis does not constitute financial advice.")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Calculate real estate investment financial metrics",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic analysis
  python calculate_metrics.py --price 12000000 --rent 35000 --expenses 177000

  # Full analysis with all costs
  python calculate_metrics.py --price 12000000 --rent 35000 --expenses 177000 \\
      --stamp-duty 600000 --registration 120000 --brokerage 142000 --renovation 1500000 \\
      --holding-years 5 --exit-cost 594000 --expected-resale 17200000

  # Custom scenarios and horizons
  python calculate_metrics.py --price 12000000 --rent 35000 --expenses 177000 \\
      --scenarios base,optimistic --horizons 3,5,7,10

  # JSON output for programmatic use
  python calculate_metrics.py --price 12000000 --rent 35000 --expenses 177000 --json
        """
    )

    # Required
    parser.add_argument("--price", type=float, required=True, help="Property purchase price (₹)")
    parser.add_argument("--rent", type=float, required=True, help="Monthly rent (₹)")
    parser.add_argument("--expenses", type=float, help="Total annual operating expenses (₹) - alternative to itemized")

    # Acquisition costs (optional, default 0)
    parser.add_argument("--stamp-duty", type=float, default=0, help="Stamp duty (₹)")
    parser.add_argument("--registration", type=float, default=0, help="Registration charges (₹)")
    parser.add_argument("--brokerage", type=float, default=0, help="Brokerage (₹)")
    parser.add_argument("--renovation", type=float, default=0, help="Renovation/furnishing (₹)")
    parser.add_argument("--legal-fees", type=float, default=0, help="Legal/due diligence fees (₹)")
    parser.add_argument("--gst", type=float, default=0, help="GST if applicable (₹)")
    parser.add_argument("--other-costs", type=float, default=0, help="Other acquisition costs (₹)")

    # Operating expenses (itemized, optional if --expenses given)
    parser.add_argument("--maintenance", type=float, default=0, help="Annual maintenance (₹)")
    parser.add_argument("--property-tax", type=float, default=0, help="Annual property tax (₹)")
    parser.add_argument("--insurance", type=float, default=0, help="Annual insurance (₹)")
    parser.add_argument("--management-fee", type=float, default=0, help="Annual management fee (₹)")
    parser.add_argument("--vacancy-allowance", type=float, default=0, help="Annual vacancy allowance (₹)")
    parser.add_argument("--society-charges", type=float, default=0, help="Annual society charges (₹)")
    parser.add_argument("--other-opex", type=float, default=0, help="Other annual operating expenses (₹)")

    # Projection parameters
    parser.add_argument("--holding-years", type=int, default=5, help="Primary holding period (years)")
    parser.add_argument("--exit-cost", type=float, default=0, help="Exit costs at sale (brokerage + tax + legal) (₹)")
    parser.add_argument("--expected-resale", type=float, required=True, help="Expected resale value at exit (₹)")
    parser.add_argument("--discount-rate", type=float, default=0.08, help="Discount rate for NPV (decimal, default 0.08)")
    parser.add_argument("--scenarios", nargs="+", choices=list(DEFAULT_SCENARIOS.keys()), help="Scenarios to run")
    parser.add_argument("--horizons", nargs="+", type=int, help="Investment horizons in years")

    # Output
    parser.add_argument("--json", action="store_true", help="Output JSON only")

    args = parser.parse_args()

    # Handle --expenses shortcut
    if args.expenses and not any([args.maintenance, args.property_tax, args.insurance,
                                   args.management_fee, args.vacancy_allowance,
                                   args.society_charges, args.other_opex]):
        args.maintenance = args.expenses

    results = run_analysis(args)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(format_output(results, args))


if __name__ == "__main__":
    main()