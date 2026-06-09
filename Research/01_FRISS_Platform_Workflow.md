# FRISS — Platform Research & Workflow

## Company Overview

**FRISS** is a Netherlands-based SaaS provider focused on **Trust Automation** for P&C insurers. The platform screens policy applications, renewals, and claims for trustworthiness, misrepresentation, and fraud—supporting straight-through processing for honest customers and escalation for high-risk cases.

- **Website:** [https://www.friss.com/](https://www.friss.com/)
- **Underwriting product:** [FRISS Underwriting Analytics / Risk Assessment at Underwriting](https://www.friss.com/products/risk-assessment-at-underwriting)
- **Demo reference:** [FRISS Enterprise Investigations (Vimeo)](https://vimeo.com/683742924?fl=pl&fe=sh)

## Relevance to Phoenix Use Case 1

FRISS is strongest at **real-time risk screening at quote/bind**, not full policy administration. It answers: *Who am I doing business with? Am I allowed to? Do I want to?*

Ideal as a **decisioning / trust layer** integrated into Phoenix’s motor underwriting workflow.

## Core Capabilities

| Capability | Description |
|------------|-------------|
| Real-time screening | Sub-second analysis of applications and renewals |
| Internal + external data | Enrichment from multiple data sources |
| Predictive analytics | Risk indicators, customer value models |
| Explainability | Screening explanations sent with every decision |
| STP enablement | Auto-accept low-risk; route high-risk to review |
| Core integrations | Guidewire PolicyCenter/ClaimCenter, Duck Creek, Sapiens |

## End-to-End Workflow (Underwriting)

```mermaid
flowchart TD
    A[Policy Application or Renewal] --> B[FRISS API / Connector Trigger]
    B --> C[Data Enrichment]
    C --> D[Internal Policy & Claims History]
    C --> E[External Data Sources]
    D --> F[Predictive Risk Models]
    E --> F
    F --> G[FRISS Score + Indicators]
    G --> H{Score vs Risk Appetite}
    H -->|Low Risk| I[STP Accept Recommendation]
    H -->|Medium| J[Underwriter Review Queue]
    H -->|High Risk / Fraud Signals| K[Reject or Investigate]
    I --> L[Core System: Bind Policy]
    J --> M[Human Review with Explanations]
    K --> N[Enterprise Investigations Workflow]
    M --> O[Approve / Decline / Override]
    N --> O
    O --> L
    G --> P[Audit Trail + Explanations to Customer]
```

### Step-by-Step

1. **Trigger** — Application or renewal event in PAS (e.g., Guidewire PolicyCenter, Duck Creek Policy).
2. **Ingest** — Customer, vehicle, broker, and identity data passed to FRISS.
3. **Enrich** — Match against internal book, external databases, industry signals.
4. **Score** — Generate standardized **FRISS Score** and risk indicators.
5. **Decide** — Apply carrier risk appetite rules:
   - **STP:** Accept automatically (e.g., “touchless trust”).
   - **Review:** Queue for underwriter with full explanation payload.
   - **Decline:** Reject with explainable reasons for customer communication.
6. **Integrate** — Return decision to core system for quote, bind, or referral.
7. **Investigate (if needed)** — High-risk cases move to structured investigation (as shown in Vimeo demo).

## Integration Workflow (Guidewire Example)

Per [FRISS–Guidewire partnership](https://www.friss.com/press/friss-and-guidewire-deliver-end-to-end-automation-of-trust):

- **PolicyCenter:** Real-time underwriting risk assessment accelerator.
- **ClaimCenter:** Fraud score on claims; automated actions by threshold.

## Integration Workflow (Duck Creek Example)

Per [FRISS–Duck Creek partner page](https://www.friss.com/partner/duck-creek-technologies/):

- **Duck Creek Claims:** FRISS Score in claims workflow.
- **Duck Creek Policy:** Underwriting Insights prefill—risk profile enrichment at quote start.

## Strengths vs. Gaps for Phoenix

| Strengths | Gaps / Considerations |
|-----------|----------------------|
| Proven trust/fraud focus (300+ implementations) | Not a full PAS; requires integration |
| Strong explainability for rejections | Motor-specific SA data sources may need configuration |
| STP-oriented for honest majority | Premium pricing is indirect (risk gate, not full rater) |
| Ecosystem connectors | Enterprise tier / licensing for African carrier scale |

## Key Metrics (Vendor Claims)

- Up to **90%** reduction in manual screening effort
- Up to **50%** faster underwriting decisions
- Case study: **$21M** fraud savings in two years (carrier-reported)

## Sources

- [FRISS Trust Automation](https://www.friss.com/)
- [Underwriting Analytics](https://www.friss.com/products/risk-assessment-at-underwriting)
- [Guidewire integration press release](https://www.friss.com/press/friss-and-guidewire-deliver-end-to-end-automation-of-trust)
- [Duck Creek partnership](https://www.friss.com/partner/duck-creek-technologies/)
