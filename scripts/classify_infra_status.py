#!/usr/bin/env python3
"""
Infrastructure Status Classification Helper

Helps classify infrastructure projects per the strict 8-code system:
1. Proposed      2. Announced      3. Approved      4. Under Construction
5. Partially Operational    6. Operational    7. Delayed    8. Cancelled

Usage:
    python classify_infra_status.py --name "Bangalore Metro Pink Line Phase 2" \
        --type "metro" --authority "BMRCL" \
        --evidence "official_site" --status-description "Phase 2A operational since Mar 2024, Phase 2B under construction, ECD Dec 2025" \
        --source-url "https://bmrc.co.in/project-status/pink-line" --source-date "2024-11-15" \
        --distance-km 2.5 --distance-type "air" \
        --output json
"""

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from typing import Optional, List
from datetime import datetime
import re


STATUS_CODES = {
    1: "Proposed",
    2: "Announced",
    3: "Approved",
    4: "Under Construction",
    5: "Partially Operational",
    6: "Operational",
    7: "Delayed",
    8: "Cancelled",
}

STATUS_CRITERIA = {
    1: "Concept/feasibility stage; no formal government approval; may appear in vision documents, master plans, or political announcements",
    2: "Publicly announced by implementing authority with intent to proceed; budget allocation indicated but statutory approvals pending",
    3: "All statutory approvals obtained (environmental, forest, land acquisition, financial); tenders may be floated",
    4: "Physical construction activity commenced on ground; mobilized contractors, visible work",
    5: "One or more sections/phases open for public use; remaining sections under construction",
    6: "Fully complete, commissioned, and functional for intended purpose",
    7: "Past originally announced/expected completion date; work still ongoing (or stalled) with revised timeline",
    8: "Officially withdrawn by authority; no intention to revive in current form",
}

PROJECT_TYPES = [
    "highway", "expressway", "metro", "rail", "suburban_rail", "airport",
    "industrial_corridor", "it_park", "logistics_hub", "education", "hospital",
    "government_project", "civic_infrastructure", "smart_city", "water_supply",
    "sewerage", "power", "other"
]

EVIDENCE_TIERS = {
    "tier1_official": "Official authority website, gazette notification, parliamentary reply",
    "tier2_industry": "Recognized consultancy report, industry association publication",
    "tier3_market": "Property portal, developer website, broker site, local publication",
    "tier4_informal": "Social media, community discussion, informal broker claim",
}


@dataclass
class InfraProject:
    name: str
    project_type: str
    authority: str
    location: str
    status_code: int
    status_description: str
    announcement_date: Optional[str] = None
    approval_date: Optional[str] = None
    construction_start_date: Optional[str] = None
    expected_completion_date: Optional[str] = None
    revised_completion_date: Optional[str] = None
    operational_date: Optional[str] = None
    distance_km: Optional[float] = None
    distance_type: str = "air"  # air or road
    source_url: Optional[str] = None
    source_publication_date: Optional[str] = None
    source_tier: str = "tier1_official"
    re_impact: str = "Medium"  # High/Medium/Low
    re_impact_rationale: str = ""
    verification_status: str = "Unverified"  # Verified/Cross-checked/Unverified/Contradicted
    confidence: str = "Medium"  # High/Medium/Low
    notes: str = ""
    phases: Optional[List[dict]] = None  # For multi-phase projects

    def to_dict(self):
        return asdict(self)


def classify_from_description(description: str, project_type: str) -> tuple[int, str]:
    """Attempt to auto-classify from description text. Returns (code, confidence_note)"""
    desc_lower = description.lower()

    # Strong indicators for each status
    indicators = {
        8: ["cancelled", "withdrawn", "scrapped", "shelved permanently", "no longer pursuing"],
        7: ["delayed", "behind schedule", "past deadline", "missed target", "revised completion", "new deadline"],
        6: ["operational", "commissioned", "inaugurated", "opened for public", "fully functional", "commercial operations"],
        5: ["partially operational", "phase 1 operational", "section open", "first phase complete", "partly functional"],
        4: ["under construction", "construction started", "work commenced", "mobilised", "breaking ground", "physical work"],
        3: ["approved", "clearance obtained", "environmental clearance", "financial closure", "tender awarded", "loa issued"],
        2: ["announced", "declared", "unveiled", "proposed in budget", "cabinet approved", "government announced"],
        1: ["proposed", "concept", "feasibility", "vision", "master plan", "under study", "pre-feasibility"],
    }

    # Check in priority order (highest status first for completed, lowest for early)
    # For completed/operational statuses, check those first
    for code in [6, 5, 4, 3, 2, 1, 7, 8]:
        for indicator in indicators[code]:
            if indicator in desc_lower:
                note = f"Matched keyword: '{indicator}'"
                return code, note

    # Default based on project type common patterns
    if project_type in ["metro", "rail", "highway", "expressway"]:
        return 1, "Defaulted to Proposed (no clear indicators found)"

    return 1, "Defaulted to Proposed (no clear indicators found)"


def validate_dates(project: InfraProject) -> List[str]:
    """Validate date consistency"""
    warnings = []

    def parse_date(d: Optional[str]) -> Optional[datetime]:
        if not d:
            return None
        try:
            return datetime.strptime(d, "%Y-%m-%d")
        except ValueError:
            warnings.append(f"Invalid date format: {d} (use YYYY-MM-DD)")
            return None

    dates = {
        "announcement": parse_date(project.announcement_date),
        "approval": parse_date(project.approval_date),
        "construction_start": parse_date(project.construction_start_date),
        "expected_completion": parse_date(project.expected_completion_date),
        "revised_completion": parse_date(project.revised_completion_date),
        "operational": parse_date(project.operational_date),
    }

    # Logical order checks
    if dates["announcement"] and dates["approval"] and dates["announcement"] > dates["approval"]:
        warnings.append("Approval date before announcement date")

    if dates["approval"] and dates["construction_start"] and dates["approval"] > dates["construction_start"]:
        warnings.append("Construction start before approval date")

    if dates["construction_start"] and dates["expected_completion"] and dates["construction_start"] > dates["expected_completion"]:
        warnings.append("Expected completion before construction start")

    if dates["expected_completion"] and dates["revised_completion"] and dates["revised_completion"] < dates["expected_completion"]:
        warnings.append("Revised completion before original expected completion (may be correct if delayed)")

    if dates["operational"] and dates["expected_completion"] and dates["operational"] < dates["expected_completion"]:
        warnings.append("Operational before expected completion (possible early delivery)")

    # Status-code vs dates consistency
    if project.status_code == 6 and not dates["operational"]:
        warnings.append("Status 'Operational' but no operational date provided")

    if project.status_code == 5 and not dates["operational"]:
        warnings.append("Status 'Partially Operational' but no operational date provided")

    if project.status_code == 4 and not dates["construction_start"]:
        warnings.append("Status 'Under Construction' but no construction start date provided")

    if project.status_code == 3 and not dates["approval"]:
        warnings.append("Status 'Approved' but no approval date provided")

    if project.status_code == 2 and not dates["announcement"]:
        warnings.append("Status 'Announced' but no announcement date provided")

    if project.status_code == 7:
        if not dates["expected_completion"] and not dates["revised_completion"]:
            warnings.append("Status 'Delayed' but no expected/revised completion dates")
        if dates["expected_completion"] and dates["revised_completion"] and dates["revised_completion"] <= dates["expected_completion"]:
            warnings.append("Delayed status but revised date not later than expected")

    return warnings


def assess_confidence(project: InfraProject) -> str:
    """Assess confidence based on source tier and verification"""
    tier_score = {"tier1_official": 3, "tier2_industry": 2, "tier3_market": 1, "tier4_informal": 0}.get(project.source_tier, 0)
    verify_score = {"Verified": 3, "Cross-checked": 2, "Unverified": 1, "Contradicted": 0}.get(project.verification_status, 0)

    total = tier_score + verify_score
    if total >= 5:
        return "High"
    elif total >= 3:
        return "Medium"
    else:
        return "Low"


def main():
    parser = argparse.ArgumentParser(
        description="Classify infrastructure project status",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Status Codes:
  1. Proposed              5. Partially Operational
  2. Announced             6. Operational
  3. Approved              7. Delayed
  4. Under Construction    8. Cancelled

Examples:
  # Manual classification
  python classify_infra_status.py --name "Bangalore Metro Pink Line Phase 2" \\
      --type metro --authority BMRCL --location "Bangalore, Karnataka" \\
      --status-code 5 --status-desc "Phase 2A operational Mar 2024, Phase 2B under construction ECD Dec 2025" \\
      --source-url "https://bmrc.co.in/project-status/pink-line" --source-date "2024-11-15" \\
      --distance-km 2.5 --re-impact High --re-rationale "Direct metro connectivity to locality" \\
      --verification Verified --output json

  # Auto-classify from description
  python classify_infra_status.py --name "Project X" --type highway --authority NHAI \\
      --auto-classify --status-desc "Construction started in January 2024, ECD March 2026" \\
      --source-url "https://nhai.gov.in/project-x" --source-date "2024-06-15"
        """
    )

    parser.add_argument("--name", required=True, help="Project name")
    parser.add_argument("--type", required=True, choices=PROJECT_TYPES, help="Project type")
    parser.add_argument("--authority", required=True, help="Implementing authority")
    parser.add_argument("--location", required=True, help="Project location (city, state)")

    # Status (manual or auto)
    parser.add_argument("--status-code", type=int, choices=range(1, 9), help="Manual status code (1-8)")
    parser.add_argument("--status-desc", required=True, help="Status description / evidence summary")
    parser.add_argument("--auto-classify", action="store_true", help="Auto-classify from status description")

    # Dates
    parser.add_argument("--announcement-date", help="Announcement date (YYYY-MM-DD)")
    parser.add_argument("--approval-date", help="Approval date (YYYY-MM-DD)")
    parser.add_argument("--construction-start-date", help="Construction start date (YYYY-MM-DD)")
    parser.add_argument("--expected-completion-date", help="Original expected completion (YYYY-MM-DD)")
    parser.add_argument("--revised-completion-date", help="Revised completion date (YYYY-MM-DD)")
    parser.add_argument("--operational-date", help="Operational date (YYYY-MM-DD)")

    # Distance & impact
    parser.add_argument("--distance-km", type=float, help="Distance from analyzed locality (km)")
    parser.add_argument("--distance-type", choices=["air", "road"], default="air", help="Distance type")
    parser.add_argument("--re-impact", choices=["High", "Medium", "Low"], default="Medium", help="RE impact level")
    parser.add_argument("--re-rationale", default="", help="Rationale for RE impact assessment")

    # Source
    parser.add_argument("--source-url", required=True, help="Source URL")
    parser.add_argument("--source-date", required=True, help="Source publication date (YYYY-MM-DD)")
    parser.add_argument("--source-tier", choices=list(EVIDENCE_TIERS.keys()), default="tier1_official", help="Source tier")

    # Verification
    parser.add_argument("--verification", choices=["Verified", "Cross-checked", "Unverified", "Contradicted"], default="Unverified")
    parser.add_argument("--confidence", choices=["High", "Medium", "Low"], help="Override confidence (auto-calculated if omitted)")
    parser.add_argument("--notes", default="", help="Additional notes")

    # Multi-phase
    parser.add_argument("--phases", help="JSON string of phase details for multi-phase projects")

    # Output
    parser.add_argument("--output", choices=["json", "text", "csv"], default="text", help="Output format")

    args = parser.parse_args()

    # Auto-classify if requested
    if args.auto_classify:
        code, note = classify_from_description(args.status_desc, args.type)
        print(f"Auto-classified as: {code} ({STATUS_CODES[code]}) — {note}", file=sys.stderr)
        status_code = code
    else:
        if args.status_code is None:
            parser.error("--status-code required unless --auto-classify used")
        status_code = args.status_code

    # Parse phases if provided
    phases = None
    if args.phases:
        try:
            phases = json.loads(args.phases)
        except json.JSONDecodeError as e:
            print(f"Error parsing phases JSON: {e}", file=sys.stderr)
            sys.exit(1)

    # Build project
    project = InfraProject(
        name=args.name,
        project_type=args.type,
        authority=args.authority,
        location=args.location,
        status_code=status_code,
        status_description=args.status_desc,
        announcement_date=args.announcement_date,
        approval_date=args.approval_date,
        construction_start_date=args.construction_start_date,
        expected_completion_date=args.expected_completion_date,
        revised_completion_date=args.revised_completion_date,
        operational_date=args.operational_date,
        distance_km=args.distance_km,
        distance_type=args.distance_type,
        source_url=args.source_url,
        source_publication_date=args.source_date,
        source_tier=args.source_tier,
        re_impact=args.re_impact,
        re_impact_rationale=args.re_rationale,
        verification_status=args.verification,
        confidence=args.confidence or "Medium",
        notes=args.notes,
        phases=phases,
    )

    # Validate
    warnings = validate_dates(project)
    if warnings:
        print("⚠️  VALIDATION WARNINGS:", file=sys.stderr)
        for w in warnings:
            print(f"  - {w}", file=sys.stderr)

    # Assess confidence if not overridden
    if not args.confidence:
        project.confidence = assess_confidence(project)

    # Output
    if args.output == "json":
        print(json.dumps(project.to_dict(), indent=2))
    elif args.output == "csv":
        # Flatten for CSV
        d = project.to_dict()
        d["status_name"] = STATUS_CODES[project.status_code]
        print(",".join(str(d.get(k, "")) for k in [
            "name", "project_type", "authority", "location", "status_code", "status_name",
            "status_description", "announcement_date", "approval_date", "construction_start_date",
            "expected_completion_date", "revised_completion_date", "operational_date",
            "distance_km", "distance_type", "source_url", "source_publication_date",
            "source_tier", "re_impact", "re_impact_rationale", "verification_status",
            "confidence", "notes"
        ]))
    else:
        # Text format
        print("=" * 60)
        print(f"INFRASTRUCTURE PROJECT: {project.name}")
        print("=" * 60)
        print(f"Type:           {project.project_type}")
        print(f"Authority:      {project.authority}")
        print(f"Location:       {project.location}")
        print(f"Status:         {project.status_code} - {STATUS_CODES[project.status_code]}")
        print(f"Criteria:       {STATUS_CRITERIA[project.status_code]}")
        print(f"Description:    {project.status_description}")
        if project.announcement_date:
            print(f"Announced:      {project.announcement_date}")
        if project.approval_date:
            print(f"Approved:       {project.approval_date}")
        if project.construction_start_date:
            print(f"Construction:   {project.construction_start_date}")
        if project.expected_completion_date:
            print(f"Expected Comp:  {project.expected_completion_date}")
        if project.revised_completion_date:
            print(f"Revised Comp:   {project.revised_completion_date}")
        if project.operational_date:
            print(f"Operational:    {project.operational_date}")
        if project.distance_km:
            print(f"Distance:       {project.distance_km} km ({project.distance_type})")
        print(f"RE Impact:      {project.re_impact} — {project.re_impact_rationale}")
        print(f"Source:         {project.source_url}")
        print(f"Source Date:    {project.source_publication_date} (Tier: {project.source_tier})")
        print(f"Access Date:    {datetime.now().strftime('%Y-%m-%d')}")
        print(f"Verification:   {project.verification_status}")
        print(f"Confidence:     {project.confidence}")
        if project.notes:
            print(f"Notes:          {project.notes}")
        if project.phases:
            print(f"\nPhases ({len(project.phases)}):")
            for i, phase in enumerate(project.phases, 1):
                print(f"  {i}. {phase.get('name', 'Unnamed')}: {phase.get('status', '?')} — {phase.get('details', '')}")


if __name__ == "__main__":
    main()