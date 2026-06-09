# Duck Creek Technologies — Platform Research & Workflow

## Company Overview

**Duck Creek** is a P&C **intelligent core** platform (Policy, Billing, Claims, Reinsurance) with an embedded **Agentic AI Platform** and **Duck Creek Intelligence** for risk signals, scoring, and workflow automation—governed by a formal Responsible AI framework.

- **Website:** [https://www.duckcreek.com/](https://www.duckcreek.com/)
- **Agentic AI Platform:** [Duck Creek Agentic AI Platform](https://www.duckcreek.com/product/agentic-ai-platform/)
- **Responsible AI:** [RAI Program](https://www.duckcreek.com/rai/)

## Relevance to Phoenix Use Case 1

Duck Creek offers **insurance-native AI embedded in core workflows**—submission triage, risk scoring, and underwriting workbench—without bolting on a separate analytics silo. FRISS integrates via **Content Exchange** for underwriting insights prefill.

## Core Capabilities

| Capability | Description |
|------------|-------------|
| Clarity Data Foundation | Unified policy, claims, billing, risk data |
| Agentic Underwriting Workbench | AI agents for intake, triage, enrichment |
| Event-driven intelligence | Real-time signals on submission, FNOL, policy change |
| Risk scoring & fraud indicators | In-workflow scores and next-best-action |
| Human-in-the-loop | Configurable boundaries; human approval of AI actions |
| AI Risk Assessment (governance) | Formal review per new AI capability |

## End-to-End Workflow (Motor / P&C Underwriting)

```mermaid
flowchart TD
    A[Quote / Application in Duck Creek Policy] --> B[Clarity Data Foundation]
    B --> C[Agentic Underwriting Workbench]
    C --> D[Intake Agent - Forms & Documents]
    D --> E[Triage Agent - Prioritize Submissions]
    E --> F[Enrichment Agent - Gather Risk Data]
    F --> G[FRISS Underwriting Insights Prefill]
    G --> H[Duck Creek Intelligence Scoring]
    H --> I[Risk Signals + Propensity + Fraud Flags]
    I --> J{Score vs Threshold}
    J -->|Low| K[STP Quote & Bind Path]
    J -->|High| L[Underwriter Workbench Review]
    L --> M[Explainable Recommendation]
    M --> N[Human Override / Approve]
    K --> O[Policy Issuance]
    N --> O
    O --> P[CRM / Broker / Customer Comms]
    H --> Q[Analytics - Drift & KPIs]
    Q --> R[Model Retraining Loop]
```

### Step-by-Step

1. **Submission** — Broker or direct channel creates quote in Duck Creek Policy.
2. **Ingest** — Agentic agents extract and validate application data.
3. **Triage** — Prioritize high-value / in-appetite opportunities.
4. **Enrich** — Pull internal history; optional FRISS risk profile prefill.
5. **Score** — Intelligence layer surfaces risk, fraud, severity signals.
6. **Decide** — STP or route to underwriter with explanations.
7. **Rate** — Rating engine applies product rules and approved models.
8. **Issue** — Bind policy; trigger billing and communications.
9. **Govern** — AI Risk Assessment and council oversight for new models.

## Agentic AI Platform (Cross-Cutting)

Per [Agentic AI Platform](https://www.duckcreek.com/product/agentic-ai-platform/):

- Connects **data → decisions → actions** across underwriting, claims, policy
- Explainable by design (what, why, supporting evidence)
- Regional model adaptation (weather, litigation, regulatory)

## FRISS Integration Workflow

From Duck Creek Content Exchange:

1. Start commercial/motor quote in **Duck Creek Policy**.
2. **FRISS Underwriting Insights** retrieves account, location, risk analysis.
3. Prefill quote fields; display underwriting flags.
4. Underwriter or STP logic acts on combined Duck Creek + FRISS view.

## Strengths vs. Gaps for Phoenix

| Strengths | Gaps / Considerations |
|-----------|----------------------|
| Single vendor core + AI | Full suite replacement is a major program |
| Strong RAI governance model | Phoenix must replicate governance even if not on Duck Creek |
| FRISS native integration | Motor-specific SA regulatory rules need local config |
| Agentic roadmap (2025–2026) | Pricing sophistication may still pair with Earnix/hx |

## Sources

- [Agentic AI Platform](https://www.duckcreek.com/product/agentic-ai-platform/)
- [Agentic AI launch blog](https://www.duckcreek.com/blog/launch-agentic-ai-platform-underwriting-claims/)
- [Responsible AI governance](https://www.duckcreek.com/blog/responsible-ai-governance-in-insurance-how-duck-creek-sets-the-standard/)
- [RAI program](https://www.duckcreek.com/rai/)
- [FRISS–Duck Creek](https://www.friss.com/partner/duck-creek-technologies/)
