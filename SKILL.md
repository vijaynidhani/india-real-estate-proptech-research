---
name: market-intelligence
description: End-to-end real estate market intelligence for identifying, researching, analyzing, and ranking property investment opportunities across Indian cities and globally.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [real-estate, market-research, investment-analysis, property-valuation, infrastructure-intelligence]
    related_skills: []
    requires_toolsets: [web]
    requires_tools: [web_search, web_extract, terminal, read_file, write_file, search_files, patch]
    config:
      - key: market-intelligence.default-country
        description: Default country for research (ISO code)
        default: "IN"
        prompt: Default country code for market research
      - key: market-intelligence.data-sources
        description: Comma-separated preferred data source tiers (1-4)
        default: "1,2,3"
        prompt: Preferred data source tiers (1=official, 2=industry, 3=market, 4=informal)
      - key: market-intelligence.scoring-weights
        description: JSON string of factor weights for investment scoring
        default: '{"infrastructure": 0.20, "economic_employment": 0.15, "capital_appreciation": 0.20, "rental_yield": 0.15, "connectivity": 0.10, "social_infrastructure": 0.10, "supply_demand": 0.05, "regulatory_risk": 0.05}'
        prompt: Investment scoring factor weights as JSON
    blueprint:
      schedule: "0 6 * * 1"
      deliver: origin
      prompt: "Run weekly market intelligence scan for configured watchlist locations and alert on significant infrastructure or price changes."
required_environment_variables: []
required_credential_files: []
---

# Market Intelligence Skill

End-to-end real estate market intelligence to identify, research, analyze, compare, and rank property investment opportunities. Designed for real estate agents to provide evidence-backed investment insights to prospective buyers. Works across Indian cities, towns, localities, and micro-markets; extensible to other countries.

## When to Use

- Researching property markets at any geographic level (country → micro-market)
- Evaluating infrastructure impact on property demand and appreciation
- Analyzing property prices, rental yields, supply-demand dynamics
- Comparing micro-markets for investment potential
- Scoring investment opportunities with transparent methodology
- Generating sales intelligence (investor briefings, broker briefings, WhatsApp/email content)
- Building evidence-backed investment theses with source traceability

## Prerequisites

- Hermes with `web` toolset enabled (provides `web_search`, `web_extract`)
- Python 3.10+ with standard library (helper scripts use `json`, `csv`, `datetime`, `math`)
- Optional: `uvx` for on-demand package installation if external libraries needed

## Quick Reference

| Task | Command / Invocation |
|------|---------------------|
| City-level analysis | `Use market-intelligence to analyze Mumbai residential market` |
| Micro-market comparison | `Compare micro-markets in Whitefield, Bangalore for rental yield` |
| Infrastructure impact | `Assess impact of Mumbai Metro Line 3 on Andheri East property prices` |
| Investment scoring | `Score investment potential of 5 localities in Pune with evidence` |
| Sales briefing | `Generate investor briefing for 2BHK in Gurgaon Sector 84` |
| Run helper script | `python ${HERMES_SKILL_DIR}/scripts/calculate_metrics.py --price 15000000 --rent 35000 --expenses 150000 --stamp-duty 750000 --brokerage 300000 --renovation 500000 --holding-years 5 --exit-cost 200000 --expected-resale 25000000` |

## Procedure

### 1. Understand Research Request

**Clarify (ask only essential questions):**
- Target geography (country/state/city/district/locality/micro-market/radius)
- Property category (residential apartments, independent floors, plots, villas, commercial, retail, industrial, warehousing, mixed-use)
- Investment horizon (3/5/10 years)
- Investor profile (capital appreciation focus, rental income focus, balanced, risk tolerance)
- Budget range (optional, for filtering)

**Proceed with stated assumptions when user provides incomplete info.**

### 2. Define Research Scope

Create a research plan covering:
- Geographic boundaries
- Property types to analyze
- Time period for historical trends
- Infrastructure projects to track
- Competitor projects to monitor
- Data source tiers to prioritize

### 3. Execute Research Workflow

Follow the 16-step workflow from the skill specification:

1. **Geographic & Economic Research** — Population, demographics, employment, economic growth, urban expansion, government plans
2. **Infrastructure Analysis** — Identify projects, classify status (Proposed→Operational), capture distance, authority, timeline, impact
3. **Property Market Analysis** — Asking prices, transaction prices, historical trends, rental prices, yields, inventory, absorption, vacancy, developer activity
4. **Micro-Market Comparison** — Rank localities on infrastructure maturity, connectivity, employment access, social infrastructure, demand, price trends, rental demand, supply pipeline, development quality, resale liquidity, regulatory risk
5. **Competitive Intelligence** — Competing projects: developer, name, location, type, config, size, price, psf, amenities, status, RERA, inventory, rental potential
6. **Investment Opportunity Identification** — Infrastructure-led appreciation, employment-driven demand, rental potential, emerging micro-markets, undervalued localities, supply-demand imbalance, development corridors
7. **Financial Analysis** — Gross/net rental yield, capital appreciation, total return (conservative/base/optimistic for 3/5/10yr)
8. **Investment Scoring** — Apply weighted framework (8 factors, 100 points), classify (High/Attractive/Moderate/Caution), add confidence & risk
9. **Evidence Validation** — Cross-check claims, prefer primary sources, flag outdated/contradictory info, distinguish facts/estimates/forecasts
10. **Sales Intelligence Generation** — Investor proposition, persona, property category, horizon, selling points, drivers, rental proposition, risks, objections/responses, qualification questions, site-visit talking points, follow-ups
11. **Report Production** — Executive Summary, Micro-Market Comparison Table, Opportunity Details, Source Register, Sales Intelligence (multiple formats)

### 4. Source Evidence Standards

**Tier Priority:**
1. **Official** — Government, development authorities, municipal corps, RERA, land registration, infrastructure authorities, gov statistics
2. **Industry** — Credible research reports, recognized consultancies, industry associations, financial institutions, economic publications
3. **Market** — Property portals, developer sites, broker sites, local publications
4. **Informal** — Social media, community discussions, informal broker claims

**For every key finding, record:**
- Claim/observation
- Source name + URL
- Source tier
- Publication date
- Access date
- Evidence summary
- Confidence level (High/Medium/Low)
- Verification status (Verified/Cross-checked/Unverified/Contradicted)

**Rules:** Never fabricate URLs. Cross-check important claims. Identify outdated info. Record contradictions. Distinguish facts/estimates/assumptions/forecasts.

### 5. Infrastructure Status Classification

Use **exact** statuses (never present proposed as completed):

| Code | Status | Definition |
|------|--------|------------|
| 1 | Proposed | Concept stage, no formal approval |
| 2 | Announced | Publicly announced by authority |
| 3 | Approved | Statutory approvals obtained |
| 4 | Under Construction | Physical work commenced |
| 5 | Partially Operational | Some sections open/in use |
| 6 | Operational | Fully complete and functional |
| 7 | Delayed | Past expected completion, still in progress |
| 8 | Cancelled | Officially withdrawn |

Capture for each project: name, location, authority, type, announcement date, approval status, construction status, expected completion, operational status, distance from analyzed locality, source URL, publication date, potential RE impact.

### 6. Financial Calculations

Use helper script `${HERMES_SKILL_DIR}/scripts/calculate_metrics.py`:

**Gross Rental Yield** = (Annual Rent / Acquisition Cost) × 100

**Net Rental Yield** = ((Annual Rent - Annual OpEx) / Total Acquisition Cost) × 100
- Total Acquisition Cost = Price + Stamp Duty + Registration + Brokerage + Renovation

**Capital Appreciation** = ((Current Value - Acquisition Value) / Acquisition Value) × 100

**Total Investment Return** (per scenario):
- Cash flows: -Acquisition Costs (Year 0), +Net Rental Income (Years 1-N), -Holding Expenses (annual), +Resale Value - Exit Costs (Year N)
- Outputs: Absolute return, Annualized return (CAGR), NPV at discount rate, IRR

**Scenarios:** Conservative / Base / Optimistic for 3, 5, 10 year horizons.

### 7. Investment Scoring Framework

| Factor | Weight | Scoring Guide (0-100) |
|--------|--------|----------------------|
| Infrastructure Development | 20% | Major projects operational=90, under construction=70, approved=50, proposed=20, none=10 |
| Economic & Employment Growth | 15% | Strong job growth + diversified economy=90, moderate=60, weak/declining=20 |
| Capital Appreciation Potential | 20% | Historical 5yr CAGR >12%=90, 8-12%=70, 5-8%=50, <5%=20 |
| Rental Demand & Yield | 15% | Gross yield >4%=90, 3-4%=70, 2-3%=50, <2%=20 |
| Connectivity | 10% | Metro+highway+airport=90, two of three=70, one=50, minimal=20 |
| Social Infrastructure | 10% | Top schools+hospitals+retail=90, good=70, basic=50, lacking=20 |
| Supply-Demand Balance | 5% | Undersupplied=90, balanced=70, oversupplied=30 |
| Regulatory & Development Risk | 5% | Clear titles, RERA, stable policy=90, some issues=60, high risk=20 |

**Investment Score** = Σ(Factor Score × Weight)

**Classification:**
- 80-100: **High Potential**
- 65-79: **Attractive**
- 50-64: **Moderate**
- Below 50: **High Caution**

**Always include:** Confidence assessment (High/Medium/Low per factor), Risk assessment (separate from score), Reasoning for each score.

### 8. Report Format

**Mandatory sections:**

1. **Executive Summary** — Geography, date, market overview, growth drivers, major infra, key indicators, attractive micro-markets, top opportunities, risks
2. **Micro-Market Comparison Table** — Location | Avg Price | Rental Yield | Demand | Infrastructure | Risk | Investment Score
3. **Investment Opportunity Details** — Location + property category, indicative range, thesis, evidence, infra drivers, rental potential, appreciation scenarios, score, evidence confidence, risks, investor persona, sales proposition, due diligence checklist
4. **Source Register** — Claim, Source, URL, Pub Date, Verification Status, Confidence
5. **Sales Intelligence** — Target investor, selling points, evidence, objections/responses, suggested next action (formats: investor briefing, property comparison, broker briefing, WhatsApp, email, social, presentation outline)

### 9. Multi-Agent Execution (if supported)

Delegate to specialized sub-agents:
- **Market Researcher** — Geographic/economic research
- **Infrastructure Analyst** — Infra/connectivity projects
- **Property Analyst** — Pricing, inventory, competition
- **Financial Analyst** — Yields, projections, scenarios
- **Risk Analyst** — Regulatory, market, development risks
- **Sales Intelligence Analyst** — Personas, propositions

Coordinator consolidates, resolves conflicts, validates calculations, produces final report.

If unavailable, perform roles sequentially. Never publish unvalidated findings.

## Pitfalls

- **Proposed ≠ Completed infra** — Always verify status; never present announced projects as operational
- **Asking ≠ Transaction prices** — Distinguish clearly; use registered transactions where available
- **Single-source claims** — Cross-check; flag unverified assertions
- **Over-precise scores** — Use ranges or "insufficient evidence" when data is thin
- **Guaranteed returns** — Never guarantee appreciation or rental income; always disclose risks
- **Outdated data** — Check publication dates; property data >6 months old needs verification
- **Missing stamp duty/registration** — Include in acquisition cost for accurate yield calculations
- **Ignoring holding costs** — Maintenance, property tax, insurance, vacancy allowance affect net yields
- **Cherry-picking comparables** — Use consistent methodology for micro-market comparison
- **Confusing gross/net yield** — Always specify which; net yield requires OpEx assumptions

## Verification

- Run helper script with known inputs to verify calculations
- Check report structure matches mandatory sections
- Verify all claims have source register entries
- Confirm infrastructure statuses use exact classification
- Validate scoring weights sum to 100%
- Test with example scenarios (city analysis, micro-market comparison, infra impact, investment evaluation, rental yield comparison, sales briefing)

## References

- `references/infrastructure-status-guide.md` — Detailed status definitions, evidence requirements
- `references/financial-formulas.md` — All formulas with worked examples
- `references/scoring-framework.md` — Factor scoring rubrics, calibration guidance
- `references/source-tier-guide.md` — Source evaluation criteria, Indian real estate specific sources
- `references/report-template.md` — Template for each report section
- `references/india-sources.md` — Key Indian data sources (RERA portals, NHAI, Metro Rail corps, Smart Cities, Census, etc.)

## Templates

- `templates/micro-market-comparison.csv` — Structured comparison template
- `templates/infrastructure-tracker.csv` — Project tracking template
- `templates/competitor-analysis.csv` — Competing project template
- `templates/source-register.csv` — Source documentation template
- `templates/investment-scorecard.csv` — Scoring worksheet template

## Helper Scripts

- `scripts/calculate_metrics.py` — Financial metrics (yields, appreciation, total return, scenarios)
- `scripts/score_investment.py` — Investment scoring with factor breakdown
- `scripts/classify_infra_status.py` — Infrastructure status classification helper
- `scripts/generate_report.py` — Report assembly from structured data
- `scripts/push_to_github.py` — Push reports to GitHub repository (requires git credentials)
- `scripts/test_skill.py` — Validation suite for skill components

## GitHub Integration

**Repository Setup:**
1. Create repository: `gh repo create market-intelligence --public` (or private)
2. Configure git credentials:
   - HTTPS: `gh auth login` or `git config credential.helper store`
   - SSH: Add SSH key to GitHub account
3. Copy config template: `cp github-config.yaml.template github-config.yaml` and edit

**Push Reports:**
```bash
# Push single report
python scripts/push_to_github.py --repo market-intelligence --report panchkula-report.md

# Push all reports
python scripts/push_to_github.py --repo market-intelligence --all-reports

# With custom owner/branch
python scripts/push_to_github.py --repo market-intelligence --owner your-username --branch main --all-reports

# Use SSH (if SSH key configured)
python scripts/push_to_github.py --repo market-intelligence --ssh --all-reports

# Dry run (show what would happen)
python scripts/push_to_github.py --repo market-intelligence --all-reports --dry-run
```

**Config Template:** `github-config.yaml.template` (copy to `github-config.yaml` and customize — never commit actual config)

**Note:** The skill does not store GitHub credentials. You must configure git authentication separately.

## Example Invocations

```bash
# City-level residential market analysis
hermes chat --toolsets skills -q "Use market-intelligence to analyze Bangalore residential apartment market for 5-year investment horizon, focus on Whitefield, Sarjapur, Electronic City micro-markets"

# Micro-market comparison
hermes chat --toolsets skills -q "Compare micro-markets in Navi Mumbai (Kharghar, Panvel, Taloja, Ulwe) for rental yield and capital appreciation potential"

# Infrastructure impact analysis
hermes chat --toolsets skills -q "Assess impact of Delhi Metro Phase 4 corridors on property prices in North Delhi localities"

# Property investment evaluation
hermes chat --toolsets skills -q "Evaluate investment potential of 3BHK in Godrej Properties, Sector 103 Gurgaon - price 1.8Cr, expected rent 45k/month"

# Rental yield comparison
hermes chat --toolsets skills -q "Compare gross and net rental yields for 2BHK apartments across Pune micro-markets (Hinjewadi, Wakad, Baner, Kharadi)"

# Investor sales briefing
hermes chat --toolsets skills -q "Generate investor briefing and WhatsApp message for NRI investor interested in Hyderabad rental income properties under 1Cr"
```

## Limitations

- No direct access to proprietary paid databases (JLL, Knight Frank, Anarock reports) — relies on public summaries
- RERA transaction data varies by state; not all states publish granular transaction prices
- Infrastructure timelines often slip; status classifications reflect latest public information
- Rental yields based on asking rents; actual achieved rents may differ
- Scoring framework is opinionated; weights configurable via config.yaml
- Does not perform legal due diligence (title verification, encumbrances, litigation)
- Currency: INR for India; configurable for other countries
- No forward-looking price predictions — only scenario analysis based on assumptions