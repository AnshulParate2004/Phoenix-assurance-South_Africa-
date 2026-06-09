# Earnix — Platform Research & Workflow

## Company Overview

**Earnix** provides **intelligent decisioning SaaS** for insurance and banking, unifying **pricing (Price-It)**, **underwriting (Underwrite-It)**, personalization, and **generative AI Copilot (Alix)** in one analytical environment.

- **Website:** [https://earnix.com/](https://earnix.com/)
- **Combined decisioning:** [Underwriting & Pricing session (Excelerate 2024)](https://earnix.com/our-insights/events/earnix-excelerate/2024/combined-decisioning-underwriting-pricing/)

## Relevance to Phoenix Use Case 1

Earnix is the benchmark for **aligning risk score with premium price**—critical for motor insurance where underwriting acceptance and rating must be consistent. Phoenix needs **combined decisioning**: accept/decline/refer + recommended premium.

## Core Products

| Product | Role in Use Case 1 |
|---------|-------------------|
| **Price-It** | GLM/ML pricing models, simulation, deployment |
| **Underwrite-It** | Underwriting rules, risk scoring, STP/referral |
| **Copilot (Alix)** | AI assist for models, scenarios, Python automation |
| **Personalization** | Customer-level price optimization (optional) |

## End-to-End Workflow (Motor Underwriting + Pricing)

```mermaid
flowchart TD
    A[Application Data] --> B[Data Ingestion - Earnix Platform]
    B --> C[Feature Engineering & Segmentation]
    C --> D[Underwrite-It Rules Engine]
    C --> E[Price-It ML / GLM Models]
    D --> F[Underwriting Decision]
    E --> G[Technical Premium]
    F --> H{Combined Decisioning}
    G --> H
    H -->|Accept + Price| I[STP Quote Output]
    H -->|Refer| J[Manual Underwriter]
    H -->|Decline| K[Decline with Reason Codes]
    I --> L[Deploy to PAS / API]
    J --> M[Simulation & Override]
    M --> L
    L --> N[Production Monitoring]
    N --> O[Drift Detection & Re-rating]
```

### Step-by-Step

1. **Ingest** — Application and historical claims data into Earnix (breaks silos).
2. **Model risk** — ML/GLM models predict loss cost, frequency, severity.
3. **Apply rules** — Underwrite-It executes appetite rules, referrals, declinations.
4. **Simulate** — What-if impact on portfolio before deployment.
5. **Combine** — Ensure price aligns with underwriting decision (joint simulation).
6. **Deploy** — Code-free promotion of approved rates/rules to production API.
7. **Monitor** — Real-time monitoring; trigger re-rating on market/drift events.
8. **Assist** — Copilot helps actuaries/underwriters build models and scenarios faster.

## Price-It Lifecycle

1. Build models (AGLM, hybrid, external model import)
2. Orchestrate and version in single environment
3. Run portfolio simulations
4. Business-led deployment scripts (no IT handoff)
5. Scheduled go-live of rate changes

## Underwrite-It Lifecycle

1. Author business rules (no heavy IT cycle)
2. Embed predictive risk scores in flow
3. STP for low-risk motor policies
4. Refer complex risks with explanation
5. Measure impact on book profitability

## Strengths vs. Gaps for Phoenix

| Strengths | Gaps / Considerations |
|-----------|----------------------|
| Best-in-class pricing + UW alignment | Not a PAS; integrates via APIs |
| Strong simulation and governance | Document/fraud OCR not native—pair with Shift/FRISS |
| Copilot accelerates actuarial work | Implementation requires clean historical data |
| 35+ countries, mature insurer base | Cost vs. build-for-African-market constraints |

## Sources

- [Earnix Price-It PDF](https://earnix.com/assets/earnix_price-it-(1).pdf)
- [Combined Decisioning (2024)](https://earnix.com/our-insights/events/earnix-excelerate/2024/combined-decisioning-underwriting-pricing/)
- [Underwrite-It marketplace listing](https://platform.softwareone.com/product/banking-insurance-underwriting-software/PCP-3607-4430)
- [Earnix Copilot announcement](https://insurtechanalyst.com/2025/02/18/earnix-unveils-generative-ai-copilot-to-redefine-pricing-and-underwriting/)
