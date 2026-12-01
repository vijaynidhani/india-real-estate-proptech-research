#!/usr/bin/env python3
"""
Test Scenarios and Validation for Market Intelligence Skill

Runs all helper scripts with known inputs to verify calculations and outputs.
"""

import subprocess
import json
import sys
import os
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"


def run_script(script_name: str, args: list) -> tuple[int, str, str]:
    """Run a script and return (exit_code, stdout, stderr)"""
    script_path = SCRIPTS_DIR / script_name
    cmd = [sys.executable, str(script_path)] + args
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    return result.returncode, result.stdout, result.stderr


def test_calculate_metrics():
    """Test financial metrics calculator with known values"""
    print("=" * 60)
    print("TEST: calculate_metrics.py")
    print("=" * 60)

    # Test case: 2BHK Bangalore example from financial-formulas.md
    # Price: 1.2Cr, Rent: 35k/month, OpEx: 1.77L/yr
    # Stamp duty: 6L, Reg: 1.2L, Brokerage: 1.42L, Reno: 15L
    # Holding: 5yr, Exit cost: 5.94L, Resale: 1.72Cr
    args = [
        "--price", "12000000",
        "--rent", "35000",
        "--maintenance", "58000",
        "--property-tax", "25000",
        "--insurance", "10000",
        "--management-fee", "34000",
        "--vacancy-allowance", "35000",
        "--society-charges", "15000",
        "--stamp-duty", "600000",
        "--registration", "120000",
        "--brokerage", "142000",
        "--renovation", "1500000",
        "--holding-years", "5",
        "--exit-cost", "594000",
        "--expected-resale", "17200000",
        "--discount-rate", "0.08",
        "--scenarios", "conservative", "base", "optimistic",
        "--horizons", "3", "5", "10",
        "--json"
    ]

    code, stdout, stderr = run_script("calculate_metrics.py", args)

    if code != 0:
        print(f"❌ FAILED (exit code {code})")
        print(stderr)
        return False

    try:
        result = json.loads(stdout)
    except json.JSONDecodeError as e:
        print(f"❌ FAILED: Invalid JSON output: {e}")
        print(stdout[:500])
        return False

    # Verify key metrics
    inputs = result["inputs"]
    current = result["current_metrics"]

    # Total acquisition cost = 12000000 + 600000 + 120000 + 142000 + 1500000 = 14362000
    expected_total = 14362000
    actual_total = inputs["total_acquisition_cost"]
    if abs(actual_total - expected_total) > 1:
        print(f"❌ Total acquisition cost mismatch: expected {expected_total}, got {actual_total}")
        return False

    # Gross yield = (35000*12) / 12000000 * 100 = 3.5%
    expected_gross = 3.5
    actual_gross = current["gross_yield"]
    if abs(actual_gross - expected_gross) > 0.05:
        print(f"❌ Gross yield mismatch: expected ~{expected_gross}%, got {actual_gross}%")
        return False

    # Net yield = ((420000 - 177000) / 14362000) * 100 = 1.69%
    expected_net = 1.69
    actual_net = current["net_yield"]
    if abs(actual_net - expected_net) > 0.05:
        print(f"❌ Net yield mismatch: expected ~{expected_net}%, got {actual_net}%")
        return False

    # Check scenarios exist
    for scenario in ["conservative", "base", "optimistic"]:
        if scenario not in result["scenarios"]:
            print(f"❌ Missing scenario: {scenario}")
            return False
        for horizon in ["3yr", "5yr", "10yr"]:
            if horizon not in result["scenarios"][scenario]:
                print(f"❌ Missing horizon {horizon} in {scenario}")
                return False

    print("✅ All assertions passed")
    print(f"   Total Acquisition Cost: ₹{actual_total:,.0f}")
    print(f"   Gross Yield: {actual_gross:.2f}%")
    print(f"   Net Yield: {actual_net:.2f}%")
    print(f"   Scenarios: {list(result['scenarios'].keys())}")
    print(f"   Horizons per scenario: {list(result['scenarios']['base'].keys())}")
    return True


def test_score_investment():
    """Test investment scoring engine"""
    print("\n" + "=" * 60)
    print("TEST: score_investment.py")
    print("=" * 60)

    args = [
        "--location", "Whitefield, Bangalore",
        "--property-type", "residential_apartment",
        "--infrastructure_development-score", "85",
        "--infrastructure_development-confidence", "High",
        "--infrastructure_development-rationale", "Metro Pink Line operational, ORR expanding, STRR Phase 1 land acquisition",
        "--infrastructure_development-sources", "S1,S6,S9",
        "--economic_employment_growth-score", "90",
        "--economic_employment_growth-confidence", "High",
        "--economic_employment_growth-rationale", "IT employment 1.2M to 1.7M in 3 years, NASSCOM projects 50k+ jobs/3yr",
        "--economic_employment_growth-sources", "S3",
        "--capital_appreciation_potential-score", "80",
        "--capital_appreciation_potential-confidence", "Medium",
        "--capital_appreciation_potential-rationale", "5yr CAGR 9.2%, demand-supply gap, infra pipeline",
        "--capital_appreciation_potential-sources", "S2,S1,S9",
        "--rental_demand_yield-score", "75",
        "--rental_demand_yield-confidence", "High",
        "--rental_demand_yield-rationale", "Gross yield 3.3%, vacancy 8-10%, corporate tenants",
        "--rental_demand_yield-sources", "S4,S5",
        "--connectivity-score", "90",
        "--connectivity-confidence", "High",
        "--connectivity-rationale", "Metro <1km, ORR 3km, Airport 35km, Suburban rail UC",
        "--connectivity-sources", "S1,S6,S10",
        "--social_infrastructure-score", "80",
        "--social_infrastructure-confidence", "Medium",
        "--social_infrastructure-rationale", "Top schools (DPS, VIVA), hospitals (Columbia, Narayana), malls (Phoenix, VR)",
        "--social_infrastructure-sources", "S7",
        "--supply-demand_balance-score", "70",
        "--supply-demand_balance-confidence", "Medium",
        "--supply-demand_balance-rationale", "Inventory 12 months, absorption 75%, waitlists for premium",
        "--supply-demand_balance-sources", "S5",
        "--regulatory_development_risk-score", "85",
        "--regulatory_development_risk-confidence", "High",
        "--regulatory_development_risk-rationale", "RERA compliance 95%+, clear titles, stable framework",
        "--regulatory_development_risk-sources", "S8",
        "--json"
    ]

    code, stdout, stderr = run_script("score_investment.py", args)

    if code != 0:
        print(f"❌ FAILED (exit code {code})")
        print(stderr)
        return False

    try:
        result = json.loads(stdout)
    except json.JSONDecodeError as e:
        print(f"❌ FAILED: Invalid JSON output: {e}")
        print(stdout[:500])
        return False

    # Verify composite score calculation
    # Manual calculation:
    # 85*0.20 + 90*0.15 + 80*0.20 + 75*0.15 + 90*0.10 + 80*0.10 + 70*0.05 + 85*0.05
    # = 17.0 + 13.5 + 16.0 + 11.25 + 9.0 + 8.0 + 3.5 + 4.25 = 82.5
    expected_composite = 82.5
    actual_composite = result["composite_score"]
    if abs(actual_composite - expected_composite) > 0.1:
        print(f"❌ Composite score mismatch: expected {expected_composite}, got {actual_composite}")
        return False

    # Classification
    expected_class = "High Potential"
    actual_class = result["classification"]
    if actual_class != expected_class:
        print(f"❌ Classification mismatch: expected {expected_class}, got {actual_class}")
        return False

    # Overall confidence
    expected_conf = "High"
    actual_conf = result["overall_confidence"]
    if actual_conf != expected_conf:
        print(f"❌ Confidence mismatch: expected {expected_conf}, got {actual_conf}")
        return False

    # Factor breakdown
    if len(result["factor_breakdown"]) != 8:
        print(f"❌ Expected 8 factors, got {len(result['factor_breakdown'])}")
        return False

    print("✅ All assertions passed")
    print(f"   Composite Score: {actual_composite}/100")
    print(f"   Classification: {actual_class}")
    print(f"   Overall Confidence: {actual_conf}")
    print(f"   Factors: {len(result['factor_breakdown'])}")
    return True


def test_classify_infra_status():
    """Test infrastructure status classifier"""
    print("\n" + "=" * 60)
    print("TEST: classify_infra_status.py")
    print("=" * 60)

    # Test manual classification
    args = [
        "--name", "Bangalore Metro Pink Line Phase 2",
        "--type", "metro",
        "--authority", "BMRCL",
        "--location", "Bangalore, Karnataka",
        "--status-code", "5",
        "--status-desc", "Phase 2A operational Mar 2024, Phase 2B under construction ECD Dec 2025",
        "--source-url", "https://bmrc.co.in/project-status/pink-line",
        "--source-date", "2024-11-15",
        "--distance-km", "2.5",
        "--re-impact", "High",
        "--re-rationale", "Direct metro connectivity to locality",
        "--verification", "Verified",
        "--output", "json"
    ]

    code, stdout, stderr = run_script("classify_infra_status.py", args)

    if code != 0:
        print(f"❌ FAILED (exit code {code})")
        print(stderr)
        return False

    try:
        result = json.loads(stdout)
    except json.JSONDecodeError as e:
        print(f"❌ FAILED: Invalid JSON output: {e}")
        print(stdout[:500])
        return False

    # Verify key fields
    if result["status_code"] != 5:
        print(f"❌ Status code mismatch: expected 5, got {result['status_code']}")
        return False

    if result["name"] != "Bangalore Metro Pink Line Phase 2":
        print(f"❌ Name mismatch")
        return False

    if result["confidence"] != "High":
        print(f"❌ Confidence mismatch: expected High, got {result['confidence']}")
        return False

    # Test auto-classification
    args_auto = [
        "--name", "Test Highway Project",
        "--type", "highway",
        "--authority", "NHAI",
        "--location", "Test City",
        "--auto-classify",
        "--status-desc", "Construction started in January 2024, ECD March 2026",
        "--source-url", "https://nhai.gov.in/test-project",
        "--source-date", "2024-06-15",
        "--output", "json"
    ]

    code, stdout, stderr = run_script("classify_infra_status.py", args_auto)

    if code != 0:
        print(f"❌ Auto-classify FAILED (exit code {code})")
        print(stderr)
        return False

    try:
        result_auto = json.loads(stdout)
    except json.JSONDecodeError as e:
        print(f"❌ Auto-classify: Invalid JSON output: {e}")
        return False

    # Should classify as "Under Construction" (code 4)
    if result_auto["status_code"] != 4:
        print(f"❌ Auto-classify mismatch: expected 4 (Under Construction), got {result_auto['status_code']}")
        return False

    print("✅ All assertions passed")
    print(f"   Manual classification: Code {result['status_code']} ({result['status_description'][:50]}...)")
    print(f"   Auto-classification: Code {result_auto['status_code']} (Under Construction)")
    return True


def test_generate_report():
    """Test report generator with template data"""
    print("\n" + "=" * 60)
    print("TEST: generate_report.py")
    print("=" * 60)

    # Create template data file
    template_file = SKILL_DIR / "test_template_data.json"
    args_template = ["--template", "--output", str(template_file)]

    code, stdout, stderr = run_script("generate_report.py", args_template)

    if code != 0:
        print(f"❌ Template generation FAILED (exit code {code})")
        print(stderr)
        return False

    # Now generate report from template
    output_file = SKILL_DIR / "test_report.md"
    args_report = ["--data", str(template_file), "--output", str(output_file)]

    code, stdout, stderr = run_script("generate_report.py", args_report)

    if code != 0:
        print(f"❌ Report generation FAILED (exit code {code})")
        print(stderr)
        return False

    # Verify report file exists and has content
    if not output_file.exists():
        print(f"❌ Report file not created")
        return False

    content = output_file.read_text()
    if len(content) < 1000:
        print(f"❌ Report too short ({len(content)} chars)")
        return False

    # Check for mandatory sections
    required_sections = [
        "Executive Summary",
        "Micro-Market Comparison",
        "Investment Opportunity",
        "Source Register",
        "Sales Intelligence",
        "Assumptions & Limitations"
    ]

    for section in required_sections:
        if section not in content:
            print(f"❌ Missing mandatory section: {section}")
            return False

    # Cleanup test files
    template_file.unlink(missing_ok=True)
    output_file.unlink(missing_ok=True)

    print("✅ All assertions passed")
    print(f"   Report length: {len(content):,} characters")
    print(f"   Mandatory sections: All present")
    return True


def test_script_help():
    """Test that all scripts show help correctly"""
    print("\n" + "=" * 60)
    print("TEST: Script help outputs")
    print("=" * 60)

    scripts = [
        "calculate_metrics.py",
        "score_investment.py",
        "classify_infra_status.py",
        "generate_report.py",
        "push_to_github.py"
    ]

    for script in scripts:
        code, stdout, stderr = run_script(script, ["--help"])
        if code != 0:
            print(f"❌ {script} --help failed (exit code {code})")
            return False
        if "usage:" not in stdout.lower() and "usage:" not in stderr.lower():
            print(f"❌ {script} --help missing usage info")
            return False
        print(f"   ✅ {script} --help works")

    return True


def main():
    """Run all tests"""
    print("MARKET INTELLIGENCE SKILL - TEST SUITE")
    print("=" * 60)

    tests = [
        ("Script Help", test_script_help),
        ("Financial Metrics Calculator", test_calculate_metrics),
        ("Investment Scoring Engine", test_score_investment),
        ("Infrastructure Classifier", test_classify_infra_status),
        ("Report Generator", test_generate_report),
    ]

    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ {name} raised exception: {e}")
            results.append((name, False))

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)

    passed = sum(1 for _, r in results if r)
    total = len(results)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status}  {name}")

    print(f"\nTotal: {passed}/{total} passed")

    if passed == total:
        print("\n🎉 ALL TESTS PASSED")
        return 0
    else:
        print(f"\n⚠️  {total - passed} TEST(S) FAILED")
        return 1


if __name__ == "__main__":
    sys.exit(main())