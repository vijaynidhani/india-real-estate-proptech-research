#!/usr/bin/env python3
"""
Investment Scoring Engine for Real Estate Market Intelligence

Calculates weighted investment scores across 8 factors:
1. Infrastructure Development (20%)
2. Economic & Employment Growth (15%)
3. Capital Appreciation Potential (20%)
4. Rental Demand & Yield (15%)
5. Connectivity (10%)
6. Social Infrastructure (10%)
7. Supply-Demand Balance (5%)
8. Regulatory & Development Risk (5%)

Usage:
    python score_investment.py --location "Whitefield, Bangalore" --property-type "residential_apartment" \
        --infra-score 80 --infra-confidence High \
        --economic-score 85 --economic-confidence High \
        --appreciation-score 75 --appreciation-confidence Medium \
        --rental-score 70 --rental-confidence High \
        --connectivity-score 80 --connectivity-confidence High \
        --social-score 75 --social-confidence Medium \
        --supply-score 65 --supply-confidence Medium \
        --regulatory-score 80 --regulatory-confidence High \
        --weights '{"infrastructure":0.20,"economic_employment":0.15,"capital_appreciation":0.20,"rental_yield":0.15,"connectivity":0.10,"social_infrastructure":0.10,"supply_demand":0.05,"regulatory_risk":0.05}'
"""

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional
from datetime import datetime


@dataclass
class FactorScore:
    name: str
    weight: float
    score: float          # 0-100
    confidence: str       # High/Medium/Low
    rationale: str        # 1-2 sentence explanation
    source_refs: List[str]  # Source register indices


@dataclass
class RiskAssessment:
    market_risk: str          # Low/Medium/High
    regulatory_risk: str
    execution_risk: str
    infra_dependency_risk: str
    concentration_risk: str
    environmental_risk: str
    liquidity_risk: str
    notes: List[str]


DEFAULT_WEIGHTS = {
    "infrastructure": 0.20,
    "economic_employment": 0.15,
    "capital_appreciation": 0.20,
    "rental_yield": 0.15,
    "connectivity": 0.10,
    "social_infrastructure": 0.10,
    "supply_demand": 0.05,
    "regulatory_risk": 0.05,
}

FACTOR_NAMES = {
    "infrastructure": "Infrastructure Development",
    "economic_employment": "Economic & Employment Growth",
    "capital_appreciation": "Capital Appreciation Potential",
    "rental_yield": "Rental Demand & Yield",
    "connectivity": "Connectivity",
    "social_infrastructure": "Social Infrastructure",
    "supply_demand": "Supply-Demand Balance",
    "regulatory_risk": "Regulatory & Development Risk",
}

CONFIDENCE_VALUES = {"High": 1.0, "Medium": 0.6, "Low": 0.3}


def calculate_composite_score(factors: Dict[str, FactorScore], weights: Dict[str, float]) -> float:
    """Calculate weighted composite score"""
    total = 0.0
    for key, factor in factors.items():
        weight = weights.get(key, 0.0)
        total += factor.score * weight
    return round(total, 1)


def classify_score(score: float) -> str:
    """Classify composite score"""
    if score >= 80:
        return "High Potential"
    elif score >= 65:
        return "Attractive"
    elif score >= 50:
        return "Moderate"
    else:
        return "High Caution"


def calculate_overall_confidence(factors: Dict[str, FactorScore], weights: Dict[str, float]) -> str:
    """Calculate weighted average confidence"""
    weighted_conf = 0.0
    total_weight = 0.0
    for key, factor in factors.items():
        weight = weights.get(key, 0.0)
        conf_value = CONFIDENCE_VALUES.get(factor.confidence, 0.3)
        weighted_conf += conf_value * weight
        total_weight += weight
    avg_conf = weighted_conf / total_weight if total_weight > 0 else 0.3
    if avg_conf >= 0.8:
        return "High"
    elif avg_conf >= 0.5:
        return "Medium"
    else:
        return "Low"


def identify_infra_dependency(factors: Dict[str, FactorScore]) -> Optional[str]:
    """Check if high score depends on uncompleted infrastructure"""
    infra_factor = factors.get("infrastructure")
    appreciation_factor = factors.get("capital_appreciation")

    if infra_factor and infra_factor.score >= 70:
        # Check if rationale mentions uncompleted projects
        if any(word in infra_factor.rationale.lower() for word in
               ["under construction", "approved", "announced", "proposed", "expected", "ec"]):
            return "Infrastructure-dependent: Score relies on uncompleted projects"
    return None


def parse_weights(weight_str: str) -> Dict[str, float]:
    """Parse weights from JSON string or use defaults"""
    if weight_str:
        try:
            weights = json.loads(weight_str)
            # Validate sum ≈ 1.0
            total = sum(weights.values())
            if abs(total - 1.0) > 0.01:
                print(f"Warning: Weights sum to {total:.3f}, not 1.0. Normalizing.", file=sys.stderr)
                weights = {k: v/total for k, v in weights.items()}
            return weights
        except json.JSONDecodeError as e:
            print(f"Error parsing weights JSON: {e}", file=sys.stderr)
            return DEFAULT_WEIGHTS
    return DEFAULT_WEIGHTS


def validate_inputs(factors: Dict[str, FactorScore], weights: Dict[str, float]) -> List[str]:
    """Validate inputs and return warnings"""
    warnings = []

    # Check all required factors present
    for key in DEFAULT_WEIGHTS:
        if key not in factors:
            warnings.append(f"Missing factor: {key} (using 0 score)")

    # Check weights match factors
    for key in weights:
        if key not in DEFAULT_WEIGHTS:
            warnings.append(f"Unknown weight key: {key}")

    # Check scores in range
    for key, factor in factors.items():
        if not 0 <= factor.score <= 100:
            warnings.append(f"Factor {key} score {factor.score} outside 0-100 range")
        if factor.confidence not in CONFIDENCE_VALUES:
            warnings.append(f"Factor {key} confidence '{factor.confidence}' not High/Medium/Low")

    # Check weights sum
    total_weight = sum(weights.values())
    if abs(total_weight - 1.0) > 0.001:
        warnings.append(f"Weights sum to {total_weight:.3f}, not 1.0")

    return warnings


def generate_scorecard(factors: Dict[str, FactorScore], weights: Dict[str, float],
                       location: str, property_type: str) -> Dict:
    """Generate complete scorecard output"""

    composite = calculate_composite_score(factors, weights)
    classification = classify_score(composite)
    overall_confidence = calculate_overall_confidence(factors, weights)
    infra_dependency = identify_infra_dependency(factors)

    # Factor breakdown
    factor_details = []
    for key in DEFAULT_WEIGHTS:
        factor = factors.get(key)
        weight = weights.get(key, 0.0)
        if factor:
            weighted = round(factor.score * weight, 2)
            factor_details.append({
                "factor": FACTOR_NAMES[key],
                "key": key,
                "score": factor.score,
                "weight": f"{weight*100:.0f}%",
                "weighted_score": weighted,
                "confidence": factor.confidence,
                "rationale": factor.rationale,
                "source_refs": factor.source_refs
            })
        else:
            factor_details.append({
                "factor": FACTOR_NAMES[key],
                "key": key,
                "score": 0,
                "weight": f"{weight*100:.0f}%",
                "weighted_score": 0,
                "confidence": "Low",
                "rationale": "Not assessed",
                "source_refs": []
            })

    return {
        "location": location,
        "property_type": property_type,
        "timestamp": datetime.now().isoformat(),
        "composite_score": composite,
        "classification": classification,
        "overall_confidence": overall_confidence,
        "infra_dependency": infra_dependency,
        "factor_breakdown": factor_details,
        "weights_used": {k: f"{v*100:.0f}%" for k, v in weights.items()},
    }


def format_scorecard(scorecard: Dict) -> str:
    """Format scorecard as human-readable text"""
    lines = []
    lines.append("=" * 70)
    lines.append(f"INVESTMENT SCORECARD: {scorecard['location']}")
    lines.append(f"Property Type: {scorecard['property_type']}")
    lines.append(f"Date: {scorecard['timestamp'][:10]}")
    lines.append("=" * 70)

    lines.append(f"\n🎯 COMPOSITE SCORE: {scorecard['composite_score']}/100")
    lines.append(f"   Classification: {scorecard['classification']}")
    lines.append(f"   Overall Confidence: {scorecard['overall_confidence']}")
    if scorecard['infra_dependency']:
        lines.append(f"   ⚠️  {scorecard['infra_dependency']}")

    lines.append("\n📊 FACTOR BREAKDOWN")
    lines.append("-" * 70)
    lines.append(f"{'Factor':<35} {'Score':>5} {'Weight':>8} {'Weighted':>8} {'Conf':>6}")
    lines.append("-" * 70)

    for f in scorecard['factor_breakdown']:
        lines.append(f"{f['factor']:<35} {f['score']:>5.1f} {f['weight']:>8} {f['weighted_score']:>8.2f} {f['confidence']:>6}")

    lines.append("-" * 70)
    total_weighted = sum(f['weighted_score'] for f in scorecard['factor_breakdown'])
    lines.append(f"{'TOTAL':<35} {'':>5} {'100%':>8} {total_weighted:>8.2f} {'':>6}")

    lines.append("\n📝 FACTOR RATIONALES")
    lines.append("-" * 70)
    for f in scorecard['factor_breakdown']:
        if f['score'] > 0:
            lines.append(f"\n{f['factor']} ({f['score']}/100, {f['confidence']} confidence)")
            lines.append(f"  Rationale: {f['rationale']}")
            if f['source_refs']:
                lines.append(f"  Sources: {', '.join(f['source_refs'])}")

    lines.append("\n⚖️  WEIGHTS USED")
    for k, v in scorecard['weights_used'].items():
        lines.append(f"  {FACTOR_NAMES.get(k, k)}: {v}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Calculate investment score for real estate opportunity",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Score with all factors
  python score_investment.py --location "Whitefield, Bangalore" --property-type "residential_apartment" \\
      --infra-score 80 --infra-confidence High --infra-rationale "Metro Phase 2 operational, ORR expanding" --infra-sources "S1,S2" \\
      --economic-score 85 --economic-confidence High --economic-rationale "IT hiring strong, 50k jobs/3yr" --economic-sources "S3" \\
      --appreciation-score 75 --appreciation-confidence Medium --appreciation-rationale "5yr CAGR 9%, demand-supply gap" --appreciation-sources "S4,S5" \\
      --rental-score 70 --rental-confidence High --rental-rationale "Gross yield 3.8%, vacancy 4%" --rental-sources "S6" \\
      --connectivity-score 80 --connectivity-confidence High --connectivity-rationale "Metro <1km, ORR access" --connectivity-sources "S2" \\
      --social-score 75 --social-confidence Medium --social-rationale "Good schools, hospitals <3km" --social-sources "S7" \\
      --supply-score 65 --supply-confidence Medium --supply-rationale "Inventory 15 months, absorption 70%" --supply-sources "S8" \\
      --regulatory-score 80 --regulatory-confidence High --regulatory-rationale "RERA compliant, clear titles" --regulatory-sources "S1"

  # Using JSON weights
  python score_investment.py --location "Test" --property-type "test" \\
      --infra-score 70 --infra-confidence Medium --infra-rationale "test" --infra-sources "" \\
      --weights '{"infrastructure":0.25,"economic_employment":0.15,"capital_appreciation":0.20,"rental_yield":0.15,"connectivity":0.10,"social_infrastructure":0.10,"supply_demand":0.03,"regulatory_risk":0.02}'
        """
    )

    parser.add_argument("--location", required=True, help="Location name")
    parser.add_argument("--property-type", required=True, help="Property type/category")

    # Factor arguments (repeated for each factor)
    for key in DEFAULT_WEIGHTS:
        name = FACTOR_NAMES[key].lower().replace(" & ", "_").replace(" ", "_")
        parser.add_argument(f"--{name}-score", type=float, help=f"{FACTOR_NAMES[key]} score (0-100)")
        parser.add_argument(f"--{name}-confidence", choices=["High", "Medium", "Low"], help="Confidence level")
        parser.add_argument(f"--{name}-rationale", help="Rationale for score")
        parser.add_argument(f"--{name}-sources", help="Comma-separated source register indices")

    parser.add_argument("--weights", help="JSON string of custom weights")
    parser.add_argument("--json", action="store_true", help="Output JSON only")

    args = parser.parse_args()

    # Build factors dict
    factors = {}
    weights = parse_weights(args.weights)

    for key in DEFAULT_WEIGHTS:
        name = FACTOR_NAMES[key].lower().replace(" & ", "_").replace(" ", "_")
        # argparse converts hyphens to underscores in attribute names
        attr_name = name.replace("-", "_")
        score = getattr(args, f"{attr_name}_score")
        confidence = getattr(args, f"{attr_name}_confidence")
        rationale = getattr(args, f"{attr_name}_rationale", "")
        sources_str = getattr(args, f"{attr_name}_sources", "")

        if score is not None:
            source_refs = [s.strip() for s in sources_str.split(",") if s.strip()] if sources_str else []
            factors[key] = FactorScore(
                name=FACTOR_NAMES[key],
                weight=weights.get(key, 0.0),
                score=score,
                confidence=confidence or "Low",
                rationale=rationale or "No rationale provided",
                source_refs=source_refs
            )

    # Validate
    warnings = validate_inputs(factors, weights)
    for w in warnings:
        print(f"Warning: {w}", file=sys.stderr)

    # Generate scorecard
    scorecard = generate_scorecard(factors, weights, args.location, args.property_type)

    if args.json:
        print(json.dumps(scorecard, indent=2))
    else:
        print(format_scorecard(scorecard))


if __name__ == "__main__":
    main()