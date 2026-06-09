# Guidewire — Platform Research & Workflow

## Company Overview

**Guidewire** provides **InsuranceSuite**—a market-leading P&C core platform including PolicyCenter (PAS), ClaimCenter, BillingCenter, plus modern cloud apps **UnderwritingCenter** and **PricingCenter** for AI-driven underwriting and rating.

- **Website:** [https://www.guidewire.com/](https://www.guidewire.com/)
- **UnderwritingCenter:** [Insurance Underwriting Software](https://www.guidewire.com/products/core-products/insurancesuite/underwritingcenter-insurance-underwriting-software)
- **PricingCenter:** [Insurance Pricing Software](https://www.guidewire.com/en/products/core-products/insurancesuite/pricingcenter-insurance-pricing-software)

## Relevance to Phoenix Use Case 1

Guidewire is the **most complete core + intelligence stack** in the benchmark set. For Phoenix, it represents the **enterprise reference architecture**: submission → triage → risk assessment → pricing → bind—with partner integrations (e.g., FRISS) for trust/fraud.

*Note: Guidewire is typically adopted by mid-to-large carriers; Phoenix may take **patterns**, not necessarily full suite replacement.*

## Core Products for Use Case 1

| Product | Role |
|---------|------|
| **UnderwritingCenter** | Pre-bind submission intake, triage, clearance, risk view |
| **PricingCenter** | Actuarial modeling, rating, deployment to market |
| **PolicyCenter** | Policy issuance, quotes, endorsements |
| **PartnerConnect (FRISS, etc.)** | Real-time fraud/trust screening |

## End-to-End Workflow (Commercial / P&C Pattern)

```mermaid
flowchart TD
    A[Broker / Digital Submission] --> B[Submission Ingestion Agent]
    B --> C[OCR + Data Extraction]
    C --> D[Enrichment - External Risk Signals]
    D --> E[AI Risk Summary]
    E --> F[Triage Agent vs Guidelines]
    F -->|Out of Appetite| G[Fast Decline]
    F -->|In Appetite| H[Clearance Agent]
    H --> I[Broker License + Sanctions Check]
    I --> J[Unified Risk Dashboard]
    J --> K[FRISS / Partner Trust Screen]
    K --> L{Combined Risk View}
    L --> M[PricingCenter Rate Calculation]
    M --> N[Explainable Premium]
    N --> O{STP Eligible?}
    O -->|Yes| P[PolicyCenter Bind]
    O -->|No| Q[Underwriter Deal Shaping]
    Q --> P
```

### Step-by-Step (UnderwritingCenter)

1. **Ingest** — Submission Ingestion Agent captures emails, PDFs, ACORD, portal data.
2. **Extract** — AI extracts and normalizes risk attributes.
3. **Enrich** — Third-party data (credit, property, sanctions, industry databases).
4. **Summarize** — AI-generated risk summary for underwriter.
5. **Triage** — Triage Agent flags out-of-appetite risks automatically.
6. **Clear** — Clearance Agent validates broker, regulatory, sanctions.
7. **Assess** — Unified view: submission data + predictive scores + partner scores (FRISS).
8. **Price** — PricingCenter models deployed via API; explainable AI (XAI).
9. **Decide** — Underwriter structures deal or STP proceeds.
10. **Bind** — Handoff to PolicyCenter for issuance.

## PricingCenter Workflow (Premium Recommendation)

1. **Data prep** — Single environment for actuarial data and models.
2. **Model** — GLM, ML, scenario analysis with governance.
3. **Validate** — Portfolio impact, regulatory compliance, XAI review.
4. **Deploy** — API push of rates to PolicyCenter and channels (minutes, not months).

## Strengths vs. Gaps for Phoenix

| Strengths | Gaps / Considerations |
|-----------|----------------------|
| End-to-end lifecycle on one ecosystem | High TCO; long implementation |
| Mature AI agents (triage, clearance, ingestion) | Optimized for commercial lines; motor personal lines need configuration |
| Strong partner ecosystem (FRISS, etc.) | May be oversized for regional African insurer initially |
| Explainable pricing (XAI) | Requires significant data maturity |

## Sources

- [UnderwritingCenter](https://www.guidewire.com/products/core-products/insurancesuite/underwritingcenter-insurance-underwriting-software)
- [Underwriting solutions](https://www.guidewire.com/en/products/solutions/solutions-for-the-insurance-lifecycle/underwriting)
- [PricingCenter](https://www.guidewire.com/en/products/core-products/insurancesuite/pricingcenter-insurance-pricing-software)
- [FRISS–Guidewire integration](https://www.friss.com/press/friss-and-guidewire-deliver-end-to-end-automation-of-trust)
