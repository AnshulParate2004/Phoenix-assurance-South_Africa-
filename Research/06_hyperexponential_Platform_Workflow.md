# hyperexponential (hx) — Platform Research & Workflow

## Company Overview

**hyperexponential (hx)** provides an **underwriting decision platform** for specialty, commercial, admitted, and reinsurance lines—unifying **pricing, risk assessment, and portfolio intelligence** with Python-based models and governed workflows.

- **Website:** [https://www.hyperexponential.com/](https://www.hyperexponential.com/)
- **Underwriters:** [hx for underwriters](https://www.hyperexponential.com/solutions/underwriters)
- **Specialty & Commercial:** [Segment page](https://www.hyperexponential.com/segments/specialty-and-commercial)

## Relevance to Phoenix Use Case 1

hx is strongest where **pricing precision and underwriting judgment** must coexist—relevant if Phoenix writes **complex motor fleets, commercial auto, or specialty risks**. For simple personal motor, hx may be more than needed unless portfolio sophistication grows.

## Core Capabilities

| Module | Function |
|--------|----------|
| Submission ingestion | AI extraction from broker documents |
| Triage | Prioritize submissions by appetite models |
| Pricing & rating | Python models; seconds-level quotes |
| Decision engine | Rules, referrals, version control |
| Portfolio intelligence | Real-time GWP, combined ratio, rate adequacy |
| Underwriting Agent | Validates AI recommendations with transparency |

## End-to-End Workflow

```mermaid
flowchart TD
    A[Broker Submission - SOV, Schedules, PDFs] --> B[AI Document Ingestion]
    B --> C[Structured Risk Profile]
    C --> D[Triage Scoring vs Appetite]
    D -->|Low Priority| E[Auto-decline or Fast Reject]
    D -->|High Priority| F[Pricing Model - Python]
    F --> G[Explainable Premium in Seconds]
    G --> H[Decision Engine Rules]
    H --> I{Referral Trigger?}
    I -->|No| J[Quote to Broker]
    I -->|Yes| K[Underwriter + Underwriting Agent]
    K --> L[Override / Adjust Terms]
    L --> J
    J --> M[Bind in PAS via API]
    M --> N[Portfolio Dashboard Update]
    N --> O[Feedback to Model Improvement]
```

### Step-by-Step

1. **Ingest** — AI structures broker submissions (reduces re-keying).
2. **Triage** — Score and route by strategy-aligned models.
3. **Price** — Run governed Python raters (converted from spreadsheets if needed).
4. **Decide** — Apply referral triggers, limits, exclusions.
5. **Review** — Underwriter uses AI agent for complex risks only.
6. **Quote** — Deliver fast, explainable price to broker.
7. **Monitor** — Portfolio KPIs update in near real time.
8. **Iterate** — Actuaries refine models without IT deployment queues.

## Spreadsheet-to-Python Transition

hx preserves existing Excel logic via AI-assisted conversion—maintaining underwriter trust and auditability.

## Strengths vs. Gaps for Phoenix

| Strengths | Gaps / Considerations |
|-----------|----------------------|
| 3–6% combined ratio improvement (vendor claim) | Oriented to specialty/commercial, not mass personal motor STP |
| 2× submission capacity without new hires | Less fraud-network focus than FRISS/Shift |
| Strong governance and audit trails | Requires actuarial/Python capability |
| API integration with PAS | Not a full core system replacement |

## Sources

- [hx for underwriters](https://www.hyperexponential.com/solutions/underwriters)
- [Specialty underwriting platform](https://www.hyperexponential.com/explore/specialty-insurance-underwriting-platform)
- [Specialty & commercial segment](https://www.hyperexponential.com/segments/specialty-and-commercial)
- [US admitted lines](https://www.hyperexponential.com/segments/us-admitted)
