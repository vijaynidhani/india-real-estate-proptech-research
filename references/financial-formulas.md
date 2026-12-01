# Financial Formulas Reference

## Core Formulas

### 1. Gross Rental Yield

```
Gross Yield (%) = (Annual Rental Income / Property Acquisition Cost) × 100

Where:
- Annual Rental Income = Monthly Rent × 12
- Property Acquisition Cost = Purchase Price (excluding transaction costs)
```

**Use case**: Quick comparison across properties; ignores all costs.

---

### 2. Net Rental Yield

```
Net Yield (%) = ((Annual Rental Income - Annual Operating Expenses) / Total Acquisition Cost) × 100

Where:
- Total Acquisition Cost = Purchase Price + Stamp Duty + Registration + Brokerage + Renovation/Furnishing
- Annual Operating Expenses = Maintenance + Property Tax + Insurance + Management Fee + Vacancy Allowance + Society Charges
```

**Typical Indian Operating Expense Assumptions (annual % of property value):**
- Maintenance: 0.5-1.0% (apartments), 0.2-0.5% (independent)
- Property Tax: 0.1-0.3% (varies by municipal corp)
- Insurance: 0.05-0.15%
- Management Fee: 5-10% of rent (if rented through agent)
- Vacancy Allowance: 1-2 months rent (8-16% of annual rent)
- Society Charges: ₹2-5/sq ft/month (apartments)

---

### 3. Capital Appreciation

```
Capital Appreciation (%) = ((Current Estimated Value - Acquisition Value) / Acquisition Value) × 100

Annualized (CAGR) = ((Current Value / Acquisition Value)^(1/Years Held) - 1) × 100
```

---

### 4. Total Acquisition Cost (India)

```
Total Acquisition Cost = 
  Base Price
  + Stamp Duty (typically 5-7% of agreement value, varies by state/gender)
  + Registration Charges (typically 1% of agreement value, capped in some states)
  + Brokerage (typically 1-2% + GST, negotiable)
  + Renovation / Furnishing (as applicable)
  + Legal / Due Diligence Fees
  + GST (if under-construction: 5% without ITC / 1% affordable; ready-to-move: nil)
```

**State-wise Stamp Duty (indicative, 2024):**
- Maharashtra: 5% (male), 4% (female) + 1% metro cess in MMR
- Karnataka: 5% + 10% surcharge = 5.5%
- Tamil Nadu: 7%
- Delhi: 4% (female), 6% (male) + 1% registration
- Gujarat: 4.9% (male), 3.9% (female)
- Telangana: 5.5% + 0.5% registration
- Haryana: 5% (urban), 3% (rural) + 1% registration
- Uttar Pradesh: 7% (male), 6% (female)
- West Bengal: 4-5% (varies by area) + 1% registration

---

### 5. Total Investment Return (Multi-Year)

**Cash Flow Model:**

```
Year 0:  -Total Acquisition Cost
Year 1-N: +Net Rental Income - Annual Holding Expenses
Year N:   +Expected Resale Value - Exit Costs
```

**Exit Costs:**
- Brokerage on sale (1-2% + GST)
- Capital Gains Tax (STCG: slab rate if <24 months; LTCG: 20% with indexation if >24 months, or 12.5% without indexation per 2024 budget)
- Legal/closing fees

**Metrics Calculated:**
- Absolute Return = Sum of all cash flows
- Annualized Return (CAGR) = (Ending Value / Beginning Value)^(1/N) - 1
  - Beginning Value = Total Acquisition Cost
  - Ending Value = Cumulative Net Rental Income + Resale Net Proceeds
- NPV = Σ(Cash Flow_t / (1 + Discount Rate)^t)
- IRR = Discount rate where NPV = 0

---

### 6. Scenario Analysis (3 Scenarios × 3 Horizons)

| Parameter | Conservative | Base | Optimistic |
|-----------|-------------|------|------------|
| Annual Price Appreciation | 3-5% | 6-9% | 10-14% |
| Annual Rent Growth | 2-3% | 4-6% | 7-10% |
| Vacancy Rate | 15-20% | 8-12% | 3-5% |
| Operating Expense Growth | 6-8% | 4-6% | 2-4% |
| Resale Discount to Market | 10-15% | 5-8% | 0-3% |

**Output per scenario per horizon (3yr, 5yr, 10yr):**
- Total Invested Capital
- Cumulative Net Rental Income
- Net Resale Proceeds
- Absolute Profit/Loss
- CAGR
- NPV (at 8-10% discount rate)
- IRR

---

### 7. Worked Example: 2BHK in Bangalore (Whitefield)

**Assumptions:**
- Purchase Price: ₹1.2 Cr
- Stamp Duty (5%): ₹6 L
- Registration (1%): ₹1.2 L
- Brokerage (1% + GST): ₹1.42 L
- Renovation: ₹15 L
- **Total Acquisition Cost: ₹1.436 Cr**

- Monthly Rent: ₹35,000
- Annual Rent: ₹4.2 L
- Operating Expenses (annual):
  - Maintenance (₹4/sq ft × 1200 sq ft × 12): ₹0.58 L
  - Property Tax: ₹0.25 L
  - Insurance: ₹0.10 L
  - Management (8% of rent): ₹0.34 L
  - Vacancy (1 month): ₹0.35 L
  - Society Charges: ₹0.15 L
  - **Total OpEx: ₹1.77 L**

**Gross Yield** = (4.2 / 120) × 100 = **3.5%**
**Net Yield** = ((4.2 - 1.77) / 143.6) × 100 = **1.69%**

**5-Year Base Scenario:**
- Price Appreciation: 7.5% p.a. → Resale Value: ₹1.2Cr × 1.075^5 = ₹1.72 Cr
- Rent Growth: 5% p.a. → Cumulative Rent: ₹4.2L × (1.05^5-1)/0.05 = ₹23.2 L
- OpEx Growth: 5% p.a. → Cumulative OpEx: ₹1.77L × (1.05^5-1)/0.05 = ₹9.8 L
- Net Rental Income: ₹13.4 L
- Exit Costs: Brokerage ₹3.44L + LTCG Tax (20% indexed) ≈ ₹2.5L = ₹5.94 L
- Net Resale: ₹1.72Cr - ₹5.94L = ₹1.66 Cr
- **Total Return**: -1.436 + 0.134 + 1.66 = **₹0.358 Cr profit**
- **CAGR**: (1.436 + 0.358) / 1.436 ^ (1/5) - 1 = **4.5% p.a.**

---

### 8. Affordability & Leverage Metrics (Optional)

**LTV (Loan-to-Value)**: Loan Amount / Property Value (typically 75-90% for residential)

**EMI Affordability**: EMI / Net Monthly Income (banks prefer <50-60%)

**Interest Cost Impact**: For leveraged purchases, adjust net yield:
```
Leveraged Net Yield = (Net Rental Income - Annual Interest) / Equity Invested
```

---

### 9. Helper Script Usage

```bash
# Calculate all metrics
python ${HERMES_SKILL_DIR}/scripts/calculate_metrics.py \
  --price 12000000 \
  --rent 35000 \
  --expenses 177000 \
  --stamp-duty 600000 \
  --registration 120000 \
  --brokerage 142000 \
  --renovation 1500000 \
  --holding-years 5 \
  --exit-cost 594000 \
  --expected-resale 17200000 \
  --scenarios conservative,base,optimistic \
  --horizons 3,5,10
```

**Output**: JSON with all metrics per scenario per horizon.

---

### 10. Assumptions Disclosure Template

Every financial analysis must include:

```
FINANCIAL ASSUMPTIONS:
- Purchase price basis: [Asking / Negotiated / Transaction registry]
- Stamp duty rate: [X%] — Source: [State govt notification date]
- Registration charges: [X%] — Source: [State govt notification date]
- Brokerage: [X% + GST] — Assumption / Quoted
- Renovation estimate: [₹X] — Basis: [Contractor quote / Rule of thumb]
- Rent estimate: [₹X/month] — Basis: [Asking / Comparable transactions / Portal average]
- Rent growth: [X% p.a.] — Basis: [Historical 5yr CAGR / Market report]
- Price appreciation: [X% p.a.] — Basis: [Historical 5yr CAGR / Infrastructure pipeline]
- Vacancy allowance: [X months/year] — Basis: [Local market norm]
- Operating expenses: [₹X/year] — Breakdown provided
- Holding period: [X years]
- Discount rate for NPV: [X%] — Basis: [Risk-free + risk premium]
- Tax assumptions: [STCG/LTCG rates per current IT Act]
- All projections are estimates, not guarantees. Actual returns will vary.
```