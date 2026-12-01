# Investment Scoring Framework

## Factor Weights (Configurable via config.yaml)

Default weights summing to 100%:

| Factor | Weight | Key Drivers |
|--------|--------|-------------|
| Infrastructure Development | 20% | Metro, highways, airports, industrial corridors, civic infra |
| Economic & Employment Growth | 15% | Job creation, GDP growth, sector diversification, major employers |
| Capital Appreciation Potential | 20% | Historical price trends, demand-supply gap, infra pipeline |
| Rental Demand & Yield | 15% | Gross/net yield, vacancy rates, rent growth, tenant profile |
| Connectivity | 10% | Road/rail/metro/air access, commute times to employment hubs |
| Social Infrastructure | 10% | Schools, hospitals, retail, recreation, community facilities |
| Supply-Demand Balance | 5% | Inventory months, absorption rate, launch vs sales ratio |
| Regulatory & Development Risk | 5% | Title clarity, RERA compliance, litigation, policy stability |

---

## Scoring Rubrics (0-100 per Factor)

### 1. Infrastructure Development (20%)

| Score | Criteria |
|-------|----------|
| 90-100 | Multiple major projects **operational** (metro + highway + airport/industrial); transformative connectivity |
| 75-89 | 1-2 major projects **operational** + 1-2 **under construction**; significant connectivity improvement |
| 60-74 | 1 major project **operational** OR 2+ **under construction/approved**; moderate impact |
| 40-59 | Projects **approved/announced** only; future potential but no current impact |
| 20-39 | Only **proposed** projects; speculative |
| 0-19 | No meaningful infrastructure pipeline |

**Evidence Required**: Project list with status codes, distances, completion timelines, authority sources.

---

### 2. Economic & Employment Growth (15%)

| Score | Criteria |
|-------|----------|
| 90-100 | Major job hub (IT/manufacturing/services); 50k+ new jobs in 3yrs; diversified economy; rising per capita income |
| 75-89 | Strong employment growth (20-50k jobs/3yr); 2+ major sectors; income growth above state average |
| 60-74 | Moderate job growth (10-20k/3yr); single dominant sector; stable income trends |
| 40-59 | Slow job growth (<10k/3yr); sector concentration risk; income stagnation |
| 20-39 | Job losses or stagnation; single employer dependency; declining economic base |
| 0-19 | Economic distress; major employer exit; population outflow |

**Evidence Required**: Government economic surveys, industry association reports, major employer announcements, labor ministry data, per capita income trends.

---

### 3. Capital Appreciation Potential (20%)

| Score | Criteria |
|-------|----------|
| 90-100 | 5yr CAGR >12% (verified transactions); strong demand-supply gap; multiple appreciation drivers |
| 75-89 | 5yr CAGR 8-12%; favorable demand-supply; 2+ appreciation drivers |
| 60-74 | 5yr CAGR 5-8%; balanced market; 1-2 drivers |
| 40-59 | 5yr CAGR 2-5%; adequate supply; limited drivers |
| 20-39 | 5yr CAGR 0-2%; oversupply signals; price stagnation |
| 0-19 | Negative 5yr CAGR; distress sales; demand collapse |

**Evidence Required**: Registered transaction price indices (not asking prices), 5yr+ time series, absorption data, launch vs sales.

**Critical**: Use **registered transaction prices** where available. If only asking prices, cap score at 70 and note limitation.

---

### 4. Rental Demand & Yield (15%)

| Score | Criteria |
|-------|----------|
| 90-100 | Gross yield >4.5%; vacancy <3%; rent growth >6% p.a.; strong tenant profile (corporate/expats) |
| 75-89 | Gross yield 3.5-4.5%; vacancy 3-6%; rent growth 4-6%; good tenant demand |
| 60-74 | Gross yield 2.5-3.5%; vacancy 6-10%; rent growth 2-4%; moderate demand |
| 40-59 | Gross yield 1.5-2.5%; vacancy 10-15%; rent growth 0-2%; weak demand |
| 20-39 | Gross yield <1.5%; vacancy >15%; rent decline; tenant shortage |
| 0-19 | Negligible rental market; high vacancy; falling rents |

**Evidence Required**: Actual leased transactions (not asking rents), vacancy surveys, property management data, rental index reports.

**Critical**: Distinguish **gross** vs **net** yield. Score based on gross yield but report both.

---

### 5. Connectivity (10%)

| Score | Criteria |
|-------|----------|
| 90-100 | Metro station <1km + Highway access <5km + Airport <30min; multi-modal hub |
| 75-89 | Two of three: metro/highway/airport within thresholds; good last-mile |
| 60-74 | One major connectivity asset (metro/highway/airport) within threshold |
| 40-59 | Basic road connectivity; public transport available but not rapid transit |
| 20-39 | Limited connectivity; dependent on single road; no planned improvements |
| 0-19 | Poor connectivity; isolated; no infra pipeline |

**Thresholds**: Metro <1km, Highway/IC access <5km, Airport <30min (off-peak), Railway station <3km.

---

### 6. Social Infrastructure (10%)

| Score | Criteria |
|-------|----------|
| 90-100 | Top-tier schools (IB/IGCSE/CBSE top 10%), multi-specialty hospitals <3km, premium retail, parks, community centers |
| 75-89 | Good schools (CBSE/ICSE top 25%), hospitals <5km, organized retail, recreational facilities |
| 60-74 | Adequate schools/hospitals <7km, basic retail, some parks |
| 40-59 | Basic schools/hospitals <10km, limited retail, minimal recreation |
| 20-39 | Distant social infra (>10km), poor quality, no organized retail |
| 0-19 | Severely lacking; no schools/hospitals in reasonable distance |

**Evidence Required**: School board results, hospital accreditation (NABH/JCI), retail brand presence, municipal recreation data.

---

### 7. Supply-Demand Balance (5%)

| Score | Criteria |
|-------|----------|
| 90-100 | Inventory <12 months; absorption >80% of launches; waitlists for key projects |
| 75-89 | Inventory 12-18 months; absorption 60-80%; balanced launch/sales |
| 60-74 | Inventory 18-24 months; absorption 40-60%; moderate oversupply |
| 40-59 | Inventory 24-36 months; absorption 25-40%; oversupplied |
| 20-39 | Inventory 36-48 months; absorption <25%; significant oversupply |
| 0-19 | Inventory >48 months; stalled projects; distress |

**Evidence Required**: RERA quarterly reports, consultant inventory reports, absorption tracking, launch vs sales data.

---

### 8. Regulatory & Development Risk (5%)

| Score | Criteria |
|-------|----------|
| 90-100 | Clear titles; all projects RERA-registered; stable policy; no litigation; approved master plan |
| 75-89 | Mostly clear; minor title issues resolvable; RERA compliance >90%; stable policy |
| 60-74 | Some title complexity; RERA compliance 70-90%; policy changes possible |
| 40-59 | Title disputes common; RERA compliance <70%; frequent policy shifts |
| 20-39 | High litigation risk; many non-RERA projects; adverse policy changes |
| 0-19 | Severe legal/regulatory issues; government acquisition risk; policy paralysis |

**Evidence Required**: RERA portal compliance check, title search reports, litigation database, policy notifications, master plan status.

---

## Composite Score Calculation

```
Investment Score = Σ(Factor_Score_i × Weight_i)

Where Factor_Score_i ∈ [0, 100], Weight_i ∈ [0, 1], ΣWeight_i = 1
```

**Classification:**

| Score Range | Label | Interpretation |
|-------------|-------|----------------|
| 80-100 | **High Potential** | Strong across most factors; suitable for core allocation |
| 65-79 | **Attractive** | Good risk-adjusted opportunity; suitable for growth allocation |
| 50-64 | **Moderate** | Mixed signals; requires specific thesis; tactical allocation only |
| <50 | **High Caution** | Significant weaknesses; avoid or speculative only |

---

## Confidence Assessment

**Per Factor Confidence (independent of score):**

| Level | Criteria |
|-------|----------|
| **High** | Multiple Tier 1/2 sources; recent data (<6 months); cross-verified |
| **Medium** | At least one Tier 1/2 source; data 6-18 months; partial verification |
| **Low** | Only Tier 3/4 sources; data >18 months; unverified or single source |

**Overall Confidence**: Weighted average of factor confidences (High=1.0, Medium=0.6, Low=0.3).

**Report**: "Overall Confidence: High/Medium/Low — [X] of 8 factors have High confidence."

---

## Risk Assessment (Separate from Score)

**Risk Dimensions** (each: Low/Medium/High):

1. **Market Risk** — Demand cyclicality, price volatility, liquidity
2. **Regulatory Risk** — Policy changes, RERA enforcement, land acquisition
3. **Execution Risk** — Developer track record, construction quality, delays
4. **Infra Dependency Risk** — Score dependent on uncompleted infra projects
5. **Concentration Risk** — Single employer/sector dependency
6. **Environmental Risk** — Flood zone, seismic, pollution, water scarcity
7. **Liquidity Risk** — Resale time, buyer pool depth, transaction costs

**Risk Summary**: List High/Medium risks with mitigation suggestions.

---

## Calibration Guidance

1. **Never assign precise scores without evidence** — Use ranges (e.g., "60-70") when data is thin
2. **Document the "why"** — Every score must have 1-2 sentence rationale with source reference
3. **Flag infra dependency** — If score >70 relies on uncompleted infra, note "Infra-dependent: [Project X, Status Y]"
4. **Adjust for property type** — Weights may shift (e.g., rental yield weight higher for commercial)
5. **Regional benchmarks** — Compare against city/state averages, not absolute thresholds only

---

## Scorecard Template

```
LOCATION: [Locality, City]
PROPERTY TYPE: [Category]
DATE: [YYYY-MM-DD]

FACTOR SCORES:
1. Infrastructure Development:     ___/100 (Weight: 20%) — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]
2. Economic & Employment Growth:  ___/100 (Weight: 15%) — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]
3. Capital Appreciation Potential: ___/100 (Weight: 20%) — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]
4. Rental Demand & Yield:         ___/100 (Weight: 15%) — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]
5. Connectivity:                  ___/100 (Weight: 10%) — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]
6. Social Infrastructure:         ___/100 (Weight: 10%) — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]
7. Supply-Demand Balance:         ___/100 (Weight: 5%)  — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]
8. Regulatory & Development Risk: ___/100 (Weight: 5%)  — Confidence: H/M/L
   Rationale: [1-2 sentences + source ref]

COMPOSITE SCORE: ___/100
CLASSIFICATION: [High Potential / Attractive / Moderate / High Caution]
OVERALL CONFIDENCE: [High / Medium / Low]
KEY RISKS: [List High/Medium risks]
INFRA DEPENDENCY: [None / Project X (Status Y, ECD: Date)]
```