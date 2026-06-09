# DataRobot Insurance AI — Platform Research & Workflow

## Company Overview

**DataRobot** is an **enterprise AI/ML platform** with insurance-specific settings (exposure, offset), business accelerators (fraud, claims triage, technical pricing), and deployment APIs—typically used to **build and operate models** that integrate into PAS, BRMS, or custom decision engines.

- **Docs:** [https://docs.datarobot.com/](https://docs.datarobot.com/)
- **Insurance settings:** [Exposure & Offset](https://docs.datarobot.com/en/docs/reference/pred-ai-ref/insurance-settings.html)

## Relevance to Phoenix Use Case 1

DataRobot fits Phoenix as the **ML engineering layer** behind Use Case 1—training risk scores, fraud propensity, and pure-premium models—rather than as a full underwriting application. It maps to **Stage 3 (AI Decision Engine)** in the Phoenix architecture diagram.

## Insurance-Specific Modeling Features

| Feature | Use in Motor Underwriting |
|---------|---------------------------|
| **Exposure** | Weight policy-years (partial-year policies) |
| **Offset** | Model residuals after known risk factors (age, territory) |
| **Prediction Explanations** | Top drivers per applicant (regulatory fairness) |
| **Deployment API** | Real-time scoring at quote time |

## End-to-End Workflow (Custom Insurance AI Stack)

```mermaid
flowchart TD
    A[Historical Policies + Claims Data] --> B[DataRobot Project Setup]
    B --> C[EDA + Feature Engineering]
    C --> D[Model Training - GLM / GBM / AutoML]
    D --> E[Insurance Exposure & Offset Config]
    E --> F[Model Validation + XAI Review]
    F --> G[Champion Model Selection]
    G --> H[Deploy to Production API]
    H --> I[Quote-Time Scoring Service]
    I --> J[Risk Score + Explanations]
    J --> K[BRMS / Rules Engine Thresholds]
    K --> L{STP / Refer / Decline}
    L --> M[PAS Integration]
    H --> N[Monitoring + Drift Alerts]
    N --> O[Retrain on New Data]
```

## Accelerator Workflows

### 1. Fraudulent Claim / Application Detection

Per [Fraud accelerator](https://docs.datarobot.com/11.0/en/docs/get-started/gs-dr5/biz-accelerators/fraud-claims.html):

1. Train on labeled fraud vs. non-fraud cases.
2. Score new applications/claims probabilistically.
3. Send scores to BRMS → high/medium/low buckets.
4. Provide **Prediction Explanations** to SIU/underwriters.
5. Automate approve/deny/refer by threshold.

*Adaptable to motor policy misrepresentation at underwriting.*

### 2. Claims Triage (FNOL → Maturity)

Per [Claims triage](https://docs.datarobot.com/en/docs/get-started/how-to/biz-accelerators/insurance-claims.html):

1. FNOL model estimates ultimate severity early.
2. Additional models at 30/60/90 days as data arrives.
3. Route to STP, standard adjuster, or expert/SIU.

### 3. Technical Pricing (Pure Premium)

Per [Technical prices accelerator](https://docs.datarobot.com/11.0/en/docs/api/accelerators/use-cases-accel/tech-prices.html):

1. Frequency × Severity or pure premium modeling.
2. Convert technical price to market premium (expenses, margin).
3. Segment loss ratio analysis.
4. Deploy for quote-time premium recommendation.

## Integration Pattern for Phoenix

| Layer | DataRobot Role |
|-------|----------------|
| Data lake | Training data source |
| Feature store | Batch + real-time features |
| Decision service | Hosted prediction API |
| Core PAS | Consumes score + explanations |
| Governance | Model registry, drift, audit |

## Strengths vs. Gaps for Phoenix

| Strengths | Gaps / Considerations |
|-----------|----------------------|
| Flexible; any insurer data schema | Requires data science team and integration build |
| Strong insurance actuarial features | No native OCR, PAS, or case management |
| Explainability built-in | Total cost = platform + build + maintain |
| Accelerators shorten time-to-value | Not “insurance-in-a-box” like Guidewire/Duck Creek |

## Sources

- [Insurance settings](https://docs.datarobot.com/en/docs/reference/pred-ai-ref/insurance-settings.html)
- [Fraudulent claim detection](https://docs.datarobot.com/11.0/en/docs/get-started/gs-dr5/biz-accelerators/fraud-claims.html)
- [Triage insurance claims](https://docs.datarobot.com/en/docs/get-started/how-to/biz-accelerators/insurance-claims.html)
- [Technical pricing accelerator](https://docs.datarobot.com/11.0/en/docs/api/accelerators/use-cases-accel/tech-prices.html)
