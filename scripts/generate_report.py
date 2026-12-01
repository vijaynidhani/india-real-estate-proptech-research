#!/usr/bin/env python3
"""
Report Generator for Market Intelligence

Assembles structured research data into the standard report format.
Can be used programmatically or as a template for manual report building.

Usage:
    python generate_report.py --data research_data.json --output report.md
    python generate_report.py --template --output template.md
"""

import argparse
import json
import sys
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any
from datetime import datetime
from pathlib import Path


@dataclass
class SourceEntry:
    index: int
    claim: str
    source: str
    tier: int
    url: str
    pub_date: str
    access_date: str
    evidence_summary: str
    verification: str  # Verified/Cross-checked/Unverified/Contradicted
    confidence: str    # High/Medium/Low


@dataclass
class MicroMarket:
    name: str
    avg_price_psf: Optional[float] = None
    gross_yield: Optional[float] = None
    net_yield: Optional[float] = None
    demand: str = "Medium"  # High/Medium/Low
    infra_score: Optional[int] = None
    connectivity_score: Optional[int] = None
    social_infra_score: Optional[int] = None
    risk: str = "Medium"  # High/Medium/Low
    investment_score: Optional[float] = None
    price_trend_cagr: Optional[float] = None
    rental_trend_cagr: Optional[float] = None
    inventory_months: Optional[float] = None
    absorption_rate: Optional[float] = None
    key_projects: List[str] = field(default_factory=list)
    infra_projects: List[str] = field(default_factory=list)
    thesis: str = ""
    ideal_investor: str = ""
    risks: List[str] = field(default_factory=list)


@dataclass
class InvestmentOpportunity:
    name: str
    location: str
    property_category: str
    configuration: str
    budget_min: float
    budget_max: float
    horizon_years: int
    thesis: List[str]
    evidence: List[Dict]  # claim, source, tier, confidence
    infra_drivers: List[Dict]  # project, status, ecd, distance, impact
    rental_potential: Dict  # conservative, base, optimistic with rent, gross_yield, net_yield, vacancy
    appreciation_scenarios: Dict  # conservative, base, optimistic with growth, exit_value, total_return, cagr
    scorecard: Dict  # from score_investment.py output
    risks: List[Dict]  # risk, likelihood, impact, mitigation
    investor_persona: Dict
    sales_proposition: Dict
    objections: List[Dict]
    due_diligence: List[str]


@dataclass
class ReportData:
    geography: str
    property_types: List[str]
    horizons: List[int]
    research_date: str
    market_overview: str
    growth_drivers: List[str]
    infra_projects: List[Dict]
    market_indicators: Dict
    micro_markets: List[MicroMarket]
    opportunities: List[InvestmentOpportunity]
    sources: List[SourceEntry]
    assumptions: Dict
    limitations: List[str]


def load_data(filepath: str) -> ReportData:
    """Load research data from JSON file"""
    with open(filepath, 'r') as f:
        data = json.load(f)

    # Convert nested structures
    micro_markets = [MicroMarket(**m) for m in data.get('micro_markets', [])]
    opportunities = [InvestmentOpportunity(**o) for o in data.get('opportunities', [])]
    sources = [SourceEntry(**s) for s in data.get('sources', [])]

    return ReportData(
        geography=data.get('geography', ''),
        property_types=data.get('property_types', []),
        horizons=data.get('horizons', [3, 5, 10]),
        research_date=data.get('research_date', datetime.now().strftime('%Y-%m-%d')),
        market_overview=data.get('market_overview', ''),
        growth_drivers=data.get('growth_drivers', []),
        infra_projects=data.get('infra_projects', []),
        market_indicators=data.get('market_indicators', {}),
        micro_markets=micro_markets,
        opportunities=opportunities,
        sources=sources,
        assumptions=data.get('assumptions', {}),
        limitations=data.get('limitations', []),
    )


def generate_executive_summary(data: ReportData) -> str:
    lines = []
    lines.append(f"# Market Intelligence Report: {data.geography}")
    lines.append(f"**Research Date:** {data.research_date}")
    lines.append(f"**Analyst:** Hermes Agent (market-intelligence skill)")
    lines.append(f"**Scope:** {', '.join(data.property_types)} | Horizons: {', '.join(f'{h}yr' for h in data.horizons)}")
    lines.append("")

    lines.append("## Executive Summary")
    lines.append(data.market_overview or "To be populated from research.")
    lines.append("")

    lines.append("## Market Overview")
    lines.append(data.market_overview or "To be populated from research.")
    lines.append("")

    lines.append("## Key Growth Drivers")
    for driver in data.growth_drivers:
        lines.append(f"- {driver}")
    if not data.growth_drivers:
        lines.append("- To be populated from research.")
    lines.append("")

    lines.append("## Major Infrastructure Developments")
    if data.infra_projects:
        lines.append("| Project | Type | Status | ECD | Distance | Impact |")
        lines.append("|---------|------|--------|-----|----------|--------|")
        for p in data.infra_projects:
            status_name = {1:"Proposed",2:"Announced",3:"Approved",4:"Under Construction",
                          5:"Partially Operational",6:"Operational",7:"Delayed",8:"Cancelled"}.get(p.get('status_code'), '?')
            lines.append(f"| {p.get('name','')} | {p.get('type','')} | {status_name} | {p.get('expected_completion','')} | {p.get('distance_km','')} km | {p.get('re_impact','')} |")
    else:
        lines.append("No major infrastructure projects identified in research scope.")
    lines.append("")

    lines.append("## Key Market Indicators")
    if data.market_indicators:
        lines.append("| Indicator | Value | Trend | Source |")
        lines.append("|-----------|-------|-------|--------|")
        for k, v in data.market_indicators.items():
            if isinstance(v, dict):
                lines.append(f"| {k} | {v.get('value','')} | {v.get('trend','')} | {v.get('source','')} |")
            else:
                lines.append(f"| {k} | {v} | — | — |")
    else:
        lines.append("To be populated from research.")
    lines.append("")

    lines.append("## Attractive Micro-Markets (Ranked)")
    if data.micro_markets:
        for i, m in enumerate(sorted(data.micro_markets, key=lambda x: x.investment_score or 0, reverse=True), 1):
            score = m.investment_score if m.investment_score is not None else 'N/A'
            lines.append(f"{i}. **{m.name}** — Score: {score}/100 — {m.thesis or 'Thesis to be added'}")
    else:
        lines.append("To be populated from research.")
    lines.append("")

    lines.append("## Top Investment Opportunities")
    if data.opportunities:
        lines.append("| # | Locality | Property Type | Budget Range | Score | Horizon | Key Driver |")
        lines.append("|---|----------|---------------|--------------|-------|---------|------------|")
        for i, opp in enumerate(data.opportunities, 1):
            lines.append(f"| {i} | {opp.location} | {opp.property_category} | ₹{opp.budget_min/1e7:.1f}-{opp.budget_max/1e7:.1f} Cr | {opp.scorecard.get('composite_score','N/A')} | {opp.horizon_years}yr | {opp.thesis[0] if opp.thesis else ''} |")
    else:
        lines.append("To be populated from research.")
    lines.append("")

    lines.append("## Risks & Uncertainties")
    # Collect unique risks from opportunities
    all_risks = set()
    for opp in data.opportunities:
        for r in opp.risks:
            all_risks.add(f"{r.get('risk','')}: {r.get('likelihood','')}/{r.get('impact','')}")
    if all_risks:
        for risk in sorted(all_risks)[:5]:
            lines.append(f"- {risk}")
    else:
        lines.append("- To be populated from research.")
    lines.append("")

    return "\n".join(lines)


def generate_micro_market_comparison(data: ReportData) -> str:
    lines = []
    lines.append("## Micro-Market Comparison")
    lines.append("")

    if not data.micro_markets:
        lines.append("No micro-market data available.")
        return "\n".join(lines)

    # Main comparison table
    lines.append("| Location | Avg Price (₹/sf) | Gross Yield | Net Yield | Demand | Infra | Connectivity | Social Infra | Risk | Investment Score |")
    lines.append("|----------|------------------|-------------|-----------|--------|-------|--------------|--------------|------|------------------|")

    for m in sorted(data.micro_markets, key=lambda x: x.investment_score or 0, reverse=True):
        price = f"{m.avg_price_psf:,.0f}" if m.avg_price_psf else "—"
        gross = f"{m.gross_yield:.2f}%" if m.gross_yield else "—"
        net = f"{m.net_yield:.2f}%" if m.net_yield else "—"
        infra = str(m.infra_score) if m.infra_score else "—"
        conn = str(m.connectivity_score) if m.connectivity_score else "—"
        social = str(m.social_infra_score) if m.social_infra_score else "—"
        score = f"{m.investment_score:.1f}" if m.investment_score else "—"

        lines.append(f"| {m.name} | {price} | {gross} | {net} | {m.demand} | {infra} | {conn} | {social} | {m.risk} | {score} |")

    lines.append("")

    # Detailed profiles
    lines.append("### Detailed Micro-Market Profiles")
    lines.append("")

    for m in data.micro_markets:
        lines.append(f"#### {m.name}")
        lines.append("")
        lines.append(f"- **Property Stock:** Predominant types, age profile, quality tier — *to be populated*")
        lines.append(f"- **Price Trend (5yr):** {m.price_trend_cagr}% CAGR" if m.price_trend_cagr else "- **Price Trend (5yr):** Data pending")
        lines.append(f"- **Rental Trend (5yr):** {m.rental_trend_cagr}% CAGR" if m.rental_trend_cagr else "- **Rental Trend (5yr):** Data pending")
        lines.append(f"- **Inventory:** {m.inventory_months} months" if m.inventory_months else "- **Inventory:** Data pending")
        lines.append(f"- **Absorption:** {m.absorption_rate}%/quarter" if m.absorption_rate else "- **Absorption:** Data pending")
        lines.append(f"- **Key Projects:** {', '.join(m.key_projects) if m.key_projects else 'To be populated'}")
        lines.append(f"- **Infrastructure:** {', '.join(m.infra_projects) if m.infra_projects else 'To be populated'}")
        lines.append(f"- **Investment Thesis:** {m.thesis or 'To be populated'}")
        lines.append(f"- **Ideal Investor:** {m.ideal_investor or 'To be populated'}")
        lines.append(f"- **Risks:** {'; '.join(m.risks) if m.risks else 'To be populated'}")
        lines.append("")

    return "\n".join(lines)


def generate_opportunity_details(data: ReportData) -> str:
    lines = []

    for opp in data.opportunities:
        lines.append(f"## Investment Opportunity: {opp.name}")
        lines.append(f"**Location:** {opp.location}")
        lines.append(f"**Property Category:** {opp.property_category}")
        lines.append(f"**Configuration:** {opp.configuration}")
        lines.append(f"**Indicative Investment Range:** ₹{opp.budget_min/1e7:.1f} - ₹{opp.budget_max/1e7:.1f} Cr (acquisition cost incl. duties)")
        lines.append(f"**Investment Horizon:** {opp.horizon_years} years")
        lines.append(f"**Research Date:** {data.research_date}")
        lines.append("")

        lines.append("### Investment Thesis")
        for t in opp.thesis:
            lines.append(f"- {t}")
        lines.append("")

        lines.append("### Supporting Evidence")
        lines.append("| Claim | Source | Tier | Confidence |")
        lines.append("|-------|--------|------|------------|")
        for e in opp.evidence:
            lines.append(f"| {e.get('claim','')} | {e.get('source','')} | {e.get('tier','')} | {e.get('confidence','')} |")
        lines.append("")

        lines.append("### Infrastructure Drivers")
        lines.append("| Project | Status | ECD | Distance | Impact |")
        lines.append("|---------|--------|-----|----------|--------|")
        for d in opp.infra_drivers:
            status_name = {1:"Proposed",2:"Announced",3:"Approved",4:"Under Construction",
                          5:"Partially Operational",6:"Operational",7:"Delayed",8:"Cancelled"}.get(d.get('status_code'), '?')
            lines.append(f"| {d.get('project','')} | {status_name} | {d.get('ecd','')} | {d.get('distance_km','')} km | {d.get('impact','')} |")
        lines.append("")

        lines.append("### Rental Potential")
        rp = opp.rental_potential
        lines.append("| Metric | Conservative | Base | Optimistic |")
        lines.append("|--------|--------------|------|------------|")
        for metric in ['monthly_rent', 'gross_yield', 'net_yield', 'vacancy']:
            row = f"| {metric.replace('_',' ').title()} |"
            for scenario in ['conservative', 'base', 'optimistic']:
                val = rp.get(scenario, {}).get(metric, '—')
                if isinstance(val, float):
                    if 'yield' in metric:
                        row += f" {val:.2f}% |"
                    elif 'rent' in metric:
                        row += f" ₹{val:,.0f} |"
                    else:
                        row += f" {val:.1f}% |"
                else:
                    row += f" {val} |"
            lines.append(row)
        lines.append("")
        lines.append(f"*Rent basis: {rp.get('basis', 'Asking / Transacted / Portal average')} — {rp.get('date', data.research_date)}*")
        lines.append("")

        lines.append("### Appreciation Scenarios")
        lines.append("| Scenario | Annual Price Growth | Exit Value (₹ Cr) | Total Return (₹ Cr) | CAGR |")
        lines.append("|----------|---------------------|-------------------|---------------------|------|")
        for scenario in ['conservative', 'base', 'optimistic']:
            s = opp.appreciation_scenarios.get(scenario, {})
            lines.append(f"| {scenario.title()} | {s.get('price_growth','—')}% | {s.get('exit_value','—')} | {s.get('total_return','—')} | {s.get('cagr','—')}% |")
        lines.append("")
        lines.append(f"*Acquisition cost: ₹{(opp.budget_min+opp.budget_max)/2/1e7:.1f} Cr (incl. stamp duty, reg, brokerage, renovation)*")
        lines.append(f"*Exit costs: Brokerage + LTCG tax (20% indexed / 12.5% non-indexed)*")
        lines.append("")

        lines.append("### Investment Scorecard")
        sc = opp.scorecard
        lines.append(f"**Composite Score:** {sc.get('composite_score','N/A')}/100")
        lines.append(f"**Classification:** {sc.get('classification','N/A')}")
        lines.append(f"**Overall Confidence:** {sc.get('overall_confidence','N/A')}")
        if sc.get('infra_dependency'):
            lines.append(f"**⚠️ Infra Dependency:** {sc['infra_dependency']}")
        lines.append("")
        lines.append("| Factor | Score | Weight | Weighted | Confidence |")
        lines.append("|--------|-------|--------|----------|------------|")
        for f in sc.get('factor_breakdown', []):
            lines.append(f"| {f['factor']} | {f['score']} | {f['weight']} | {f['weighted_score']} | {f['confidence']} |")
        lines.append("")

        lines.append("### Key Risks")
        lines.append("| Risk | Likelihood | Impact | Mitigation |")
        lines.append("|------|------------|--------|------------|")
        for r in opp.risks:
            lines.append(f"| {r.get('risk','')} | {r.get('likelihood','')} | {r.get('impact','')} | {r.get('mitigation','')} |")
        lines.append("")

        lines.append("### Target Investor Persona")
        p = opp.investor_persona
        lines.append(f"- **Profile:** {p.get('profile','')}")
        lines.append(f"- **Objective:** {p.get('objective','')}")
        lines.append(f"- **Horizon:** {p.get('horizon','')}")
        lines.append(f"- **Risk Appetite:** {p.get('risk_appetite','')}")
        lines.append(f"- **Budget:** {p.get('budget','')}")
        lines.append(f"- **Decision Triggers:** {p.get('triggers','')}")
        lines.append("")

        lines.append("### Sales Proposition")
        sp = opp.sales_proposition
        lines.append(f"**Headline:** {sp.get('headline','')}")
        lines.append("**3 Key Selling Points:**")
        for i, point in enumerate(sp.get('selling_points', []), 1):
            lines.append(f"  {i}. {point}")
        lines.append("")
        lines.append("**Appreciation Drivers:**")
        for d in sp.get('appreciation_drivers', []):
            lines.append(f"  - {d}")
        lines.append("")
        lines.append("**Rental Income Proposition:**")
        lines.append(f"  {sp.get('rental_proposition','')}")
        lines.append("")

        lines.append("### Common Objections & Responses")
        lines.append("| Objection | Evidence-Based Response |")
        lines.append("|-----------|-------------------------|")
        for o in opp.objections:
            lines.append(f"| {o.get('objection','')} | {o.get('response','')} |")
        lines.append("")

        lines.append("### Due Diligence Checklist")
        for item in opp.due_diligence:
            lines.append(f"- [ ] {item}")
        lines.append("")

        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def generate_source_register(data: ReportData) -> str:
    lines = []
    lines.append("## Source Register")
    lines.append("")
    lines.append("| # | Claim | Source | Tier | URL | Pub Date | Access Date | Verification | Confidence |")
    lines.append("|---|-------|--------|------|-----|----------|-------------|--------------|------------|")

    for s in data.sources:
        url_display = s.url[:60] + "..." if len(s.url) > 60 else s.url
        claim_display = s.claim[:80] + "..." if len(s.claim) > 80 else s.claim
        lines.append(f"| {s.index} | {claim_display} | {s.source} | {s.tier} | {url_display} | {s.pub_date} | {s.access_date} | {s.verification} | {s.confidence} |")

    lines.append("")
    lines.append("**Verification Status Definitions:**")
    lines.append("- **Verified:** Confirmed by Tier 1 source or cross-checked across ≥2 independent Tier 1/2 sources")
    lines.append("- **Cross-checked:** Consistent across multiple sources (may include Tier 3)")
    lines.append("- **Unverified:** Single source only; not independently confirmed")
    lines.append("- **Contradicted:** Sources disagree; noted in report with both views")
    lines.append("")

    return "\n".join(lines)


def generate_sales_intelligence(data: ReportData) -> str:
    lines = []
    lines.append("## Sales Intelligence")
    lines.append("")

    if not data.opportunities:
        lines.append("No opportunities defined for sales intelligence generation.")
        return "\n".join(lines)

    # Use first opportunity as primary (or could iterate all)
    opp = data.opportunities[0]

    lines.append("### Target Investor Profile")
    p = opp.investor_persona
    lines.append(f"- **Profile:** {p.get('profile','')}")
    lines.append(f"- **Objective:** {p.get('objective','')}")
    lines.append(f"- **Horizon:** {p.get('horizon','')}")
    lines.append(f"- **Risk Appetite:** {p.get('risk_appetite','')}")
    lines.append(f"- **Budget:** {p.get('budget','')}")
    lines.append(f"- **Decision Triggers:** {p.get('triggers','')}")
    lines.append("")

    lines.append("### Evidence-Backed Selling Points")
    sp = opp.sales_proposition
    for i, point in enumerate(sp.get('selling_points', []), 1):
        lines.append(f"{i}. **{point}** — *Evidence: [Source ref]* — *Confidence: [H/M/L]*")
    lines.append("")

    lines.append("### Objection Handling Card")
    lines.append("| Objection | Response |")
    lines.append("|-----------|----------|")
    for o in opp.objections:
        lines.append(f"| {o.get('objection','')} | {o.get('response','')} |")
    lines.append("")

    lines.append("### Investor Qualification Questions")
    questions = [
        "What is your investment horizon? (3/5/10+ years)",
        "Is your primary goal capital appreciation, rental income, or both?",
        "What is your budget range (all-in)?",
        "Are you financing or all-cash?",
        "What is your risk tolerance for delayed infrastructure?",
        "Do you need liquidity within 2 years?",
        "Are you comfortable with under-construction vs ready-to-move?",
        "What is your tax residency status? (Impacts LTCG/STCG)",
    ]
    for i, q in enumerate(questions, 1):
        lines.append(f"{i}. {q}")
    lines.append("")

    lines.append("### Site Visit Talking Points")
    points = [
        "**Arrival/Approach:** Connectivity experience, road quality, signage",
        "**Project Entry:** Security, landscaping, first impression",
        "**Sample Unit:** Layout efficiency, ventilation, finishes, view",
        "**Amenities:** Clubhouse, sports, green space — condition & usage",
        "**Neighborhood Walk:** Walk to metro/station/mall/school — time it",
        "**Construction Quality:** Check corners, fittings, common areas",
        "**Resident Interaction:** If possible, chat with 1-2 residents",
        "**Surrounding Development:** Visible cranes, new roads, commercial activity",
    ]
    for point in points:
        lines.append(f"- {point}")
    lines.append("")

    lines.append("### Output Formats")
    lines.append("")
    lines.append("#### A. Investor Briefing (2-Page PDF)")
    lines.append("- Executive summary + opportunity details + scorecard + risks + next steps")
    lines.append("")

    lines.append("#### B. Property Comparison (1-Page)")
    lines.append("| Parameter | This Opportunity | Alternative 1 | Alternative 2 |")
    lines.append("|-----------|------------------|---------------|---------------|")
    lines.append("| Location | | | |")
    lines.append("| Price (₹ Cr) | | | |")
    lines.append("| Gross Yield | | | |")
    lines.append("| Net Yield | | | |")
    lines.append("| 5yr CAGR (est) | | | |")
    lines.append("| Infra Score | | | |")
    lines.append("| Risk Level | | | |")
    lines.append("| Investment Score | | | |")
    lines.append("")

    lines.append("#### C. Broker Briefing (Internal)")
    lines.append("- Key facts, talking points, objections, qualification questions, commission structure")
    lines.append("")

    lines.append("#### D. WhatsApp Message")
    lines.append("```")
    lines.append(f"🏠 *Investment Opportunity: {opp.name}*")
    lines.append(f"📍 {opp.location} | {opp.configuration} | ₹{opp.budget_min/1e7:.1f}-{opp.budget_max/1e7:.1f} Cr")
    lines.append("")
    lines.append("✅ *Why Now:*")
    for point in sp.get('selling_points', [])[:3]:
        lines.append(f"• {point}")
    lines.append("")
    rp_base = opp.rental_potential.get('base', {})
    app_base = opp.appreciation_scenarios.get('base', {})
    lines.append("📊 *Returns (5yr Base):")
    lines.append(f"• Net Rental Yield: {rp_base.get('net_yield','—')}%")
    lines.append(f"• Capital Appreciation: {app_base.get('price_growth','—')}% p.a.")
    lines.append(f"• Total CAGR: {app_base.get('cagr','—')}%")
    lines.append("")
    lines.append(f"🎯 *Best For:* {p.get('profile','')}")
    lines.append(f"⚠️ *Key Risk:* {opp.risks[0].get('risk','') if opp.risks else 'TBD'}")
    lines.append("📋 *Due Diligence:* RERA verified, clear title, builder track record")
    lines.append("")
    lines.append("👉 Interested? Reply for site visit & detailed brochure.")
    lines.append("```")
    lines.append("")

    lines.append("#### E. Email Campaign (3-Sequence)")
    lines.append("**Email 1 — Awareness:** Market insight + opportunity teaser")
    lines.append("**Email 2 — Evidence:** Detailed data + scorecard + comparables")
    lines.append("**Email 3 — Action:** Site visit invitation + limited inventory/price alert")
    lines.append("")

    lines.append("#### F. Social Media Content")
    lines.append("- **LinkedIn:** Professional insight post with 1 chart + key takeaway")
    lines.append("- **Instagram:** Carousel — Location → Infra → Project → Returns → CTA")
    lines.append("- **Twitter/X:** Thread — 5 tweets: Context, Infra, Data, Returns, CTA")
    lines.append("")

    lines.append("#### G. Sales Presentation Outline (10 Slides)")
    slides = [
        "Title: Opportunity Name + Tagline",
        "Market Context: City/Region Overview",
        "Micro-Market Deep Dive",
        "Infrastructure Catalyst",
        "Property & Project Details",
        "Financial Analysis: Yields + Scenarios",
        "Investment Scorecard",
        "Risk & Mitigation",
        "Investor Fit & Persona",
        "Next Steps & Contact",
    ]
    for i, slide in enumerate(slides, 1):
        lines.append(f"{i}. {slide}")
    lines.append("")

    return "\n".join(lines)


def generate_assumptions_limitations(data: ReportData) -> str:
    lines = []
    lines.append("## Assumptions & Limitations")
    lines.append("")

    lines.append("### Financial Assumptions")
    a = data.assumptions
    lines.append(f"- Stamp duty: {a.get('stamp_duty_pct', 'X')}% — Source: {a.get('stamp_duty_source', 'State notification date')}")
    lines.append(f"- Registration: {a.get('registration_pct', 'Y')}% — Source: {a.get('registration_source', 'State notification date')}")
    lines.append(f"- Brokerage: {a.get('brokerage_pct', 'Z')}% + GST — {a.get('brokerage_basis', 'Assumption / Quoted')}")
    lines.append(f"- Renovation: ₹{a.get('renovation', 'Amt')} — Basis: {a.get('renovation_basis', 'Quote / Rule of thumb')}")
    lines.append(f"- Rent estimate: ₹{a.get('rent_monthly', 'X')}/month — Basis: {a.get('rent_basis', 'Asking / Transacted / Portal avg')}")
    lines.append(f"- Rent growth: {a.get('rent_growth', 'X')}% p.a. — Basis: {a.get('rent_growth_basis', 'Historical / Market report')}")
    lines.append(f"- Price appreciation: {a.get('price_appreciation', 'X')}% p.a. — Basis: {a.get('price_appreciation_basis', 'Historical / Infra pipeline')}")
    lines.append(f"- Vacancy: {a.get('vacancy_months', 'X')} months/year — Basis: {a.get('vacancy_basis', 'Local norm / PM data')}")
    lines.append(f"- Operating expenses: ₹{a.get('opex_annual', 'X')}/year — Breakdown in financial model")
    lines.append(f"- Holding period: {a.get('holding_period', 'X')} years")
    lines.append(f"- Discount rate: {a.get('discount_rate', 'X')}% — Basis: {a.get('discount_basis', 'Risk-free + premium')}")
    lines.append(f"- Tax: STCG (slab <24m), LTCG (20% indexed / 12.5% non-indexed >24m)")
    lines.append("")

    lines.append("### Methodological Limitations")
    for lim in data.limitations:
        lines.append(f"- {lim}")
    if not data.limitations:
        lines.append("- Registered transaction data: Available / Limited / Unavailable for [locality]")
        lines.append("- Rental data: Based on asking / achieved rents; actual may vary ±X%")
        lines.append("- Infrastructure timelines: Per authority announcements; historically X% delay rate")
        lines.append("- Scoring weights: Default framework; adjustable per investor mandate")
        lines.append("- No legal due diligence performed — recommend independent verification")
        lines.append("- No physical site inspection — observations from secondary sources only")
        lines.append("- Currency: INR; no FX hedging considered for NRI investors")
        lines.append("- Projections are estimates, not guarantees. Past performance ≠ future results.")
    lines.append("")

    lines.append("### Data Vintage")
    lines.append(f"- Latest primary data: {data.research_date}")
    lines.append(f"- Latest consultant report: {a.get('latest_consultant_report', 'YYYY-MM-DD')}")
    lines.append(f"- Latest infra status check: {a.get('latest_infra_check', 'YYYY-MM-DD')}")
    lines.append("")

    return "\n".join(lines)


def generate_full_report(data: ReportData) -> str:
    """Generate complete report in standard format"""
    sections = [
        generate_executive_summary(data),
        generate_micro_market_comparison(data),
        generate_opportunity_details(data),
        generate_source_register(data),
        generate_sales_intelligence(data),
        generate_assumptions_limitations(data),
    ]
    return "\n".join(sections)


def create_template() -> str:
    """Create a template JSON structure for research data"""
    template = {
        "geography": "Whitefield, Bangalore, Karnataka",
        "property_types": ["residential_apartment"],
        "horizons": [3, 5, 10],
        "research_date": "2024-12-01",
        "market_overview": "Whitefield is Bangalore's established IT corridor...",
        "growth_drivers": [
            "Metro Phase 2 (Pink Line) operational since March 2024",
            "Continued IT/ITeS hiring — 50k+ jobs added in 3 years",
            "ORR expansion and peripheral ring road progress"
        ],
        "infra_projects": [
            {
                "name": "Bangalore Metro Pink Line Phase 2",
                "type": "metro",
                "status_code": 5,
                "expected_completion": "2025-12-31",
                "distance_km": 2.5,
                "re_impact": "High"
            }
        ],
        "market_indicators": {
            "avg_price_psf": {"value": "8500", "trend": "↑", "source": "JLL Q3 2024"},
            "gross_rental_yield": {"value": "3.2%", "trend": "→", "source": "Anarock Q3 2024"},
            "price_cagr_5yr": {"value": "8.5%", "trend": "—", "source": "NHB Residex"},
            "inventory_months": {"value": "14", "trend": "↓", "source": "Knight Frank Q3 2024"}
        },
        "micro_markets": [
            {
                "name": "Whitefield Main",
                "avg_price_psf": 9200,
                "gross_yield": 3.0,
                "net_yield": 1.5,
                "demand": "High",
                "infra_score": 85,
                "connectivity_score": 90,
                "social_infra_score": 80,
                "risk": "Low",
                "investment_score": 78,
                "price_trend_cagr": 9.2,
                "rental_trend_cagr": 5.0,
                "inventory_months": 12,
                "absorption_rate": 75,
                "key_projects": ["Prestige Tech Park", "Brigade Tech Gardens"],
                "infra_projects": ["Metro Pink Line", "ORR Expansion"],
                "thesis": "Core IT corridor with metro connectivity, strong rental demand",
                "ideal_investor": "NRI seeking rental income + appreciation, 5-7yr horizon",
                "risks": ["Price premium vs peripherals", "Construction dust/noise ongoing"]
            }
        ],
        "opportunities": [
            {
                "name": "2BHK in Whitefield IT Corridor",
                "location": "Whitefield Main, Bangalore",
                "property_category": "residential_apartment",
                "configuration": "2BHK, 1100-1200 sf",
                "budget_min": 11000000,
                "budget_max": 13500000,
                "horizon_years": 5,
                "thesis": [
                    "Metro operational — immediate connectivity boost",
                    "IT employment growth sustain rental demand",
                    "Limited new supply in core Whitefield"
                ],
                "evidence": [
                    {"claim": "Metro Pink Line Phase 2A operational Mar 2024", "source": "BMRCL", "tier": 1, "confidence": "High"},
                    {"claim": "5yr price CAGR 9.2% in Whitefield", "source": "NHB Residex", "tier": 1, "confidence": "High"}
                ],
                "infra_drivers": [
                    {"project": "Metro Pink Line Phase 2", "status_code": 5, "ecd": "2025-12-31", "distance_km": 1.2, "impact": "Direct station access"}
                ],
                "rental_potential": {
                    "basis": "Portal asking rents × 0.9 adjustment",
                    "date": "2024-12-01",
                    "conservative": {"monthly_rent": 30000, "gross_yield": 2.8, "net_yield": 1.3, "vacancy": 15},
                    "base": {"monthly_rent": 35000, "gross_yield": 3.3, "net_yield": 1.7, "vacancy": 10},
                    "optimistic": {"monthly_rent": 40000, "gross_yield": 3.8, "net_yield": 2.1, "vacancy": 5}
                },
                "appreciation_scenarios": {
                    "conservative": {"price_growth": 5, "exit_value": 1.45, "total_return": 0.35, "cagr": 4.2},
                    "base": {"price_growth": 8, "exit_value": 1.75, "total_return": 0.55, "cagr": 6.8},
                    "optimistic": {"price_growth": 11, "exit_value": 2.10, "total_return": 0.85, "cagr": 9.5}
                },
                "scorecard": {
                    "composite_score": 76.5,
                    "classification": "Attractive",
                    "overall_confidence": "High",
                    "infra_dependency": None,
                    "factor_breakdown": [],
                    "weights_used": {}
                },
                "risks": [
                    {"risk": "Metro Phase 2B delay", "likelihood": "Medium", "impact": "Medium", "mitigation": "Base case already assumes 2025 ECD"},
                    {"risk": "IT hiring slowdown", "likelihood": "Low", "impact": "High", "mitigation": "Diversified employer base"}
                ],
                "investor_persona": {
                    "profile": "NRI / HNI",
                    "objective": "Balanced (rental + appreciation)",
                    "horizon": "5-7 years",
                    "risk_appetite": "Medium",
                    "budget": "₹1.1-1.35 Cr all-in",
                    "triggers": "Metro operational confirmation, rental yield >3%"
                },
                "sales_proposition": {
                    "headline": "Metro-connected 2BHK in Bangalore's prime IT corridor — 3.3% gross yield + 8% appreciation potential",
                    "selling_points": [
                        "Metro station <500m — operational since March 2024",
                        "3.3% gross rental yield with 5% annual rent growth",
                        "8% price CAGR supported by IT employment growth"
                    ],
                    "appreciation_drivers": ["Metro connectivity", "IT job growth", "Supply constraints"],
                    "rental_proposition": "₹35k/month achievable; corporate tenant profile; 10% vacancy"
                },
                "objections": [
                    {"objection": "Prices already high", "response": "Vs peers: 15% discount to Koramangala; vs replacement cost: at parity"},
                    {"objection": "Metro delayed", "response": "Phase 2A already operational; Phase 2B 70% complete per BMRCL Nov 2024 update"}
                ],
                "due_diligence": [
                    "Verify RERA registration & quarterly updates",
                    "Title search & encumbrance certificate (30+ years)",
                    "Approved building plan vs actual construction",
                    "Completion certificate / Occupancy certificate status",
                    "Society formation & maintenance corpus",
                    "Property tax paid up to date",
                    "No litigation / court orders on project/land",
                    "Water/electricity connection status",
                    "Measure carpet area vs agreement",
                    "Check for structural issues / seepage (resale)"
                ]
            }
        ],
        "sources": [
            {
                "index": 1,
                "claim": "Bangalore Metro Pink Line Phase 2A operational since March 2024",
                "source": "BMRCL",
                "tier": 1,
                "url": "https://bmrc.co.in/project-status/pink-line",
                "pub_date": "2024-11-15",
                "access_date": "2024-12-01",
                "evidence_summary": "Phase 2A (Kalena Agrahara to South Ramp) 13.8km operational",
                "verification": "Verified",
                "confidence": "High"
            }
        ],
        "assumptions": {
            "stamp_duty_pct": 5,
            "stamp_duty_source": "Karnataka Stamp Act notification 2023",
            "registration_pct": 1,
            "registration_source": "Karnataka Registration Act",
            "brokerage_pct": 1,
            "brokerage_basis": "Market standard + 18% GST",
            "renovation": 1500000,
            "renovation_basis": "Contractor quote for semi-furnished",
            "rent_monthly": 35000,
            "rent_basis": "Portal asking rents × 0.9 adjustment",
            "rent_growth": 5,
            "rent_growth_basis": "Historical 5yr CAGR + metro premium",
            "price_appreciation": 8,
            "price_appreciation_basis": "Historical 5yr CAGR + infra pipeline",
            "vacancy_months": 1.2,
            "vacancy_basis": "Local property manager data",
            "opex_annual": 177000,
            "holding_period": 5,
            "discount_rate": 8,
            "discount_basis": "Risk-free (7%) + 1% real estate premium",
            "latest_consultant_report": "2024-10-15",
            "latest_infra_check": "2024-11-20"
        },
        "limitations": [
            "Registered transaction data: Limited for Whitefield; used NHB Residex + consultant indices",
            "Rental data: Based on portal asking rents × 0.9 adjustment; achieved rents may vary ±10%",
            "Infrastructure timelines: Per BMRCL announcements; historically 15-20% delay rate for Phase 2",
            "Scoring weights: Default framework; adjustable per investor mandate",
            "No legal due diligence performed — recommend independent verification",
            "No physical site inspection — observations from secondary sources only",
            "Currency: INR; no FX hedging considered for NRI investors",
            "Projections are estimates, not guarantees. Past performance ≠ future results."
        ]
    }
    return json.dumps(template, indent=2)


def main():
    parser = argparse.ArgumentParser(
        description="Generate market intelligence report from structured data",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate report from data file
  python generate_report.py --data research_data.json --output report.md

  # Create template data file
  python generate_report.py --template --output research_data_template.json
        """
    )

    parser.add_argument("--data", help="Input JSON file with research data")
    parser.add_argument("--output", help="Output report file (Markdown)")
    parser.add_argument("--template", action="store_true", help="Generate template JSON structure")

    args = parser.parse_args()

    if args.template:
        content = create_template()
        if args.output:
            with open(args.output, 'w') as f:
                f.write(content)
            print(f"Template written to {args.output}")
        else:
            print(content)
        return

    if not args.data:
        parser.error("--data required unless --template used")

    data = load_data(args.data)
    report = generate_full_report(data)

    if args.output:
        with open(args.output, 'w') as f:
            f.write(report)
        print(f"Report written to {args.output}")
    else:
        print(report)


if __name__ == "__main__":
    main()