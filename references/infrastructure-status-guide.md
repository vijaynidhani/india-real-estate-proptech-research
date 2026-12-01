# Infrastructure Status Classification Guide

## Status Definitions (Strict — Never Present Proposed as Completed)

| Code | Status | Criteria | Evidence Required |
|------|--------|----------|-------------------|
| 1 | **Proposed** | Concept/feasibility stage; no formal government approval; may appear in vision documents, master plans, or political announcements | Master plan document, feasibility study, press release from elected official (not executing authority) |
| 2 | **Announced** | Publicly announced by implementing authority with intent to proceed; budget allocation indicated but statutory approvals pending | Official press release from authority (NHAI, Metro Rail Corp, State Govt), budget speech, cabinet note |
| 3 | **Approved** | All statutory approvals obtained (environmental, forest, land acquisition, financial); tenders may be floated | Gazette notification, environmental clearance letter, financial closure letter, tender documents |
| 4 | **Under Construction** | Physical construction activity commenced on ground; mobilized contractors, visible work | Site photographs, contractor mobilization reports, progress reports from authority, site visit confirmation |
| 5 | **Partially Operational** | One or more sections/phases open for public use; remaining sections under construction | Inauguration notice, operational section map, ridership/traffic data for operational section, authority press release |
| 6 | **Operational** | Fully complete, commissioned, and functional for intended purpose | Completion certificate, commercial operations date notification, full ridership/traffic data, maintenance handover |
| 7 | **Delayed** | Past originally announced/expected completion date; work still ongoing (or stalled) with revised timeline | Revised completion date announcement, parliamentary/assembly reply, CAG report, RTI response, authority update |
| 8 | **Cancelled** | Officially withdrawn by authority; no intention to revive in current form | Official withdrawal notification, cabinet decision, authority board resolution, parliamentary statement |

## Classification Rules

1. **Source Hierarchy for Status**: Official authority website > Gazette notification > Parliamentary reply > Credible media report > Informal source
2. **Date Anchoring**: Every status assignment must cite a source with publication date. Status without dated source = "Unverified"
3. **Phase-Level Classification**: For multi-phase projects (e.g., metro corridors), classify EACH phase separately. Do not roll up to project level.
4. **Distance Measurement**: Straight-line distance from project boundary/alignment to analyzed locality centroid. Specify "air distance" vs "road distance".
5. **Impact Assessment**: Qualitative (High/Medium/Low) + rationale. High = direct connectivity to locality, station within 1km, or project passes through. Medium = 1-3km, indirect benefit. Low = >3km, city-wide effect only.

## Evidence Capture Template

For EACH infrastructure project, capture:

```
Project Name:
Location (City/District/Alignment):
Implementing Authority:
Project Type: [Highway/Expressway/Metro/Rail/Airport/Industrial Corridor/IT Park/Logistics Hub/Education/Hospital/Govt Project/Civic]
Status Code: [1-8]
Status Description: [per above table]
Announcement Date: [YYYY-MM-DD]
Approval Date: [YYYY-MM-DD or N/A]
Construction Start Date: [YYYY-MM-DD or N/A]
Expected Completion Date: [YYYY-MM-DD]
Actual/Revised Completion Date: [YYYY-MM-DD or N/A]
Operational Date: [YYYY-MM-DD or N/A]
Distance from Analyzed Locality: [km, air/road]
Source URL: [direct link to authority page/notification]
Source Publication Date: [YYYY-MM-DD]
Access Date: [YYYY-MM-DD]
Potential RE Impact: [High/Medium/Low + 1-2 sentence rationale]
Verification Status: [Verified/Cross-checked/Unverified/Contradicted]
Confidence: [High/Medium/Low]
Notes: [contradictions, phased status, funding issues, land acquisition status]
```

## Indian Context — Key Authorities by Project Type

| Project Type | Primary Authority | Secondary Sources |
|--------------|-------------------|-------------------|
| National Highways/Expressways | NHAI (nhai.gov.in) | MoRTH, State PWD |
| State Highways | State PWD | State Govt Budget |
| Metro Rail | Metro Rail Corporation (city-specific) | State Urban Dev Dept, DMRC (for consultancy) |
| Suburban Rail | Indian Railways / MRVC / State Govt | Railway Budget, Pink Book |
| Airports | AAI / Private Concessionaire | MoCA, PIB releases |
| Industrial Corridors | NICDC / State Industrial Dev Corp | DPIIT, State Govt |
| IT Parks | STPI / State IT Dept / Private Dev | State IT Policy, SEZ notifications |
| Logistics/Warehousing | NLDS / State Logistics Policy | DPIIT, NHAI (MMLP) |
| Smart Cities | SPV / Municipal Corp / MoHUA | Smart Cities Mission portal |
| AMRUT/Water/Sewerage | Municipal Corp / State Urban Dev | MoHUA, State Budget |

## Status Verification Checklist

- [ ] Source is official authority (not media interpretation)
- [ ] Source date is within 6 months (older = flag for re-verification)
- [ ] Status code matches criteria exactly
- [ ] For "Under Construction": evidence of physical work (not just tender awarded)
- [ ] For "Partially Operational": specific operational section identified
- [ ] For "Delayed": original vs revised date both captured
- [ ] Distance measured correctly (air vs road specified)
- [ ] Impact assessment has specific rationale (not generic)
- [ ] Contradictions between sources noted
- [ ] Phased projects: each phase classified separately