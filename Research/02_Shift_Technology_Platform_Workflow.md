# Shift Technology — Platform Research & Workflow

## Company Overview

**Shift Technology** is a Boston/Paris-based **AI decisioning platform** for insurance. It combines **generative, agentic, and predictive AI** across underwriting, claims, fraud, and subrogation—positioned as an overlay that integrates with insurer core systems via API.

- **Website:** [https://www.shift-technology.com/](https://www.shift-technology.com/)
- **Fraud & Risk:** [Shift Fraud & Risk Solutions](https://www.shift-technology.com/en-gb/solutions/fraud-risk)
- **Decisioning Platform:** [Insurance Decisioning Platform](https://www.shift-technology.com/en-gb/products/insurance-decisioning-platform)

## Relevance to Phoenix Use Case 1

Shift provides an **AI decisioning layer** that can score underwriting risk, detect fraud patterns, and route cases—similar to Phoenix architecture Stage 3 (AI Decision Engine) and Stage 4 (Human-in-the-Loop).

**Shift Underwriting Risk Detection** (with planned case management) aligns directly with motor application screening.

## Core Capabilities

| Capability | Description |
|------------|-------------|
| Insurance Data Network (IDN) | Cross-carrier insights to detect networked fraud |
| Explainable AI | Auditable reasoning for investigators and underwriters |
| Document analysis | Auto-extract/validate IDs, invoices, medical records |
| Agentic AI | Triage, investigation plans, task automation |
| Case management | End-to-end SIU workflow (claims fraud; underwriting planned) |
| API integration | Embeds in existing PAS and claims systems |

## End-to-End Workflow (Underwriting Risk)

```mermaid
flowchart TD
    A[Application / Policy Event] --> B[Shift API Ingestion]
    B --> C[IDN Cross-Carrier Enrichment]
    B --> D[Internal Insurer Data]
    C --> E[Predictive + Generative AI Analysis]
    D --> E
    E --> F[Anomaly & Fraud Pattern Detection]
    E --> G[Underwriting Risk Score]
    F --> H[Explainable Alerts]
    G --> H
    H --> I{Priority / Severity}
    I -->|Low| J[STP Recommendation]
    I -->|Medium| K[Underwriter Queue + AI Brief]
    I -->|High| L[Investigation Case]
    K --> M[Generative Summary + Next Steps]
    L --> N[Agentic Investigation Plan]
    M --> O[Human Decision]
    N --> O
    J --> P[Core System Action]
    O --> P
    P --> Q[Analytics & Model Feedback]
```

### Step-by-Step

1. **Intake** — Policy application or renewal data received via API from PAS or broker portal.
2. **Enrich** — Combine insurer data with **IDN** and third-party sources.
3. **Analyze** — Predictive models score risk; generative AI summarizes submission.
4. **Detect** — Flag anomalies (documents, entities, treatment patterns, reused photos, etc.).
5. **Triage** — Classify into STP, standard review, or SIU/investigation track.
6. **Assist** — Deliver prediction explanations and recommended next actions.
7. **Resolve** — Human approves/declines; outcome feeds performance tracking.
8. **Learn** — Continuous improvement from investigation outcomes and new data.

## Claims Workflow (Complementary)

Shift Claims uses **AI agents** from FNOL to closure:

- Extract and structure claim events and documents
- Classify complexity (coverage, liability, fraud, injury, etc.)
- Prioritize and assign (handler vs. STP agent)
- Integrate with claims management, payments, communications

*Phoenix can mirror this pattern for motor claims after underwriting.*

## Strengths vs. Gaps for Phoenix

| Strengths | Gaps / Considerations |
|-----------|----------------------|
| Broad lifecycle coverage (UW + claims + fraud) | Premium rating may still need Earnix/hx/Guidewire PricingCenter |
| IDN valuable for fraud networks | IDN coverage in South Africa may vary |
| Strong agentic roadmap | Enterprise licensing and implementation complexity |
| Integrated case management for SIU | Underwriting case management was planned post-2023 |

## Key Metrics (Vendor Claims)

- **300M+** policyholders globally impacted by Shift products
- Stops **millions** in network fraud exposure (customer stories)

## Sources

- [Fraud & Risk](https://www.shift-technology.com/en-gb/solutions/fraud-risk)
- [Insurance Decisioning Platform](https://www.shift-technology.com/en-gb/products/insurance-decisioning-platform)
- [Shift Claims](https://www.shift-technology.com/en-gb/products/claims)
- [Case Management PR (Dec 2023)](https://www.prnewswire.com/news-releases/shift-technology-debuts-integrated-case-management-for-claims-fraud-detection-302018645.html)
