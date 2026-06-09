# Use Case 1 — AI Risk Assessment in Underwriting

## Business Scenario

A customer applies for a **motor insurance policy**. The AI system must:

1. Analyze the customer profile (demographics, driving history, vehicle details)
2. Check historical claims (internal and, where available, industry data)
3. Evaluate risk indicators (location, vehicle type, usage, prior losses)
4. Detect suspicious patterns (misrepresentation, fraud rings, anomalies)
5. Recommend premium pricing (actuarially sound, market-aligned)
6. Assign a risk score (for straight-through processing vs. human review)

## Desired Outcome

| Dimension | Target |
|-----------|--------|
| Speed | Near real-time quote and bind for low-risk applicants |
| Accuracy | Pricing aligned to true risk; fewer adverse selections |
| Fraud / trust | Early detection of dishonest or high-risk applicants |
| Compliance | Explainable decisions, audit trails, fair treatment |
| Operations | STP for majority of policies; experts focus on exceptions |

## Reference Architecture (Phoenix Target State)

The architecture diagram in `WhatsApp Image 2026-05-21 at 6.32.21 PM.jpeg` defines eight stages:

1. **Input Sources** — applications, ID, broker data, historical policy/claims
2. **Document Intelligence** — OCR, classification, extraction, validation
3. **AI Decision Engine** — underwriting, fraud, risk scoring, pricing, rules + ML
4. **Human-in-the-Loop** — STP (low risk) vs. underwriter/investigator escalation
5. **Core Workflow** — quote, issuance, premium adjustment, communication
6. **Enterprise Integration** — PAS, claims, CRM, ERP, APIs, broker portal
7. **Analytics & Governance** — KPIs, drift, compliance, RBAC
8. **Business Outcomes** — faster turnaround, lower fraud, better pricing, profitability

**Foundation:** Secure data lake, ETL, MDM, cloud/hybrid deployment.  
**Feedback loop:** Model retraining from analytics back to the decision engine.

## Benchmark Platforms (Competitive Landscape)

Phoenix has identified seven vendors closest to the desired capability:

| # | Platform | Primary Strength for Use Case 1 |
|---|----------|-------------------------------|
| 1 | [FRISS](01_FRISS_Platform_Workflow.md) | Trust automation, real-time underwriting fraud/risk screening |
| 2 | [Shift Technology](02_Shift_Technology_Platform_Workflow.md) | AI decisioning layer, fraud + claims + underwriting agents |
| 3 | [Guidewire](03_Guidewire_Platform_Workflow.md) | Full InsuranceSuite + UnderwritingCenter + PricingCenter |
| 4 | [Duck Creek](04_Duck_Creek_Platform_Workflow.md) | Insurance-native agentic AI embedded in core workflows |
| 5 | [Earnix](05_Earnix_Platform_Workflow.md) | Combined pricing + underwriting decisioning (Price-It / Underwrite-It) |
| 6 | [hyperexponential (hx)](06_hyperexponential_Platform_Workflow.md) | Specialty/commercial pricing + underwriting decision platform |
| 7 | [DataRobot Insurance AI](07_DataRobot_Insurance_AI_Platform_Workflow.md) | ML platform + insurance accelerators (fraud, triage, pricing) |

See [08_Platform_Comparison_Summary.md](08_Platform_Comparison_Summary.md) for side-by-side comparison.

## External Reference

- **FRISS Enterprise Investigations demo:** [FRISS demo on Vimeo](https://vimeo.com/683742924?fl=pl&fe=sh) — illustrates investigation workflow for flagged high-risk cases (post-underwriting / claims context).

## Motor Insurance — Typical Data Flow (Phoenix Context)

```mermaid
flowchart LR
    A[Motor Application] --> B[Profile + Vehicle Data]
    B --> C[Claims History Lookup]
    C --> D[Risk Indicators Engine]
    D --> E{Suspicious Pattern?}
    E -->|No| F[Risk Score + Premium]
    E -->|Yes| G[Escalation Queue]
    F --> H{Score < Threshold?}
    H -->|Yes| I[STP Bind]
    H -->|No| J[Underwriter Review]
    G --> J
    J --> K[Approve / Decline / Refer]
```

---

*Document version: 1.0 | Date: 2026-05-23 | Project: Phoenix Assurance South Africa*
