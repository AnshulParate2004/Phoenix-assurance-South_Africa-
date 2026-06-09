# Phoenix Assurance — AI Motor Underwriting Approach

## Executive Summary

Phoenix Assurance South Africa will implement **Use Case 1: AI Risk Assessment in Underwriting** for motor policies using a **layered, Africa-ready architecture** inspired by industry leaders (FRISS, Shift, Guidewire, Duck Creek, Earnix, hx, DataRobot) but optimized for **pragmatic delivery**: integrate with existing systems, own core ML IP, and comply with South African insurance regulation and fairness expectations.

**Tagline (from architecture vision):** *Secure. Compliant. Transparent. AI-Driven. Built for the Future of Insurance in Africa.*

---

## 1. Business Objectives

| Objective | KPI (Target) |
|-----------|--------------|
| Faster quotes | Median quote time < 2 minutes for STP-eligible risks |
| Better risk selection | Improved loss ratio vs. prior year book |
| Fraud reduction | % of flagged misrepresentation caught pre-bind |
| Pricing accuracy | Premium within actuarial band; reduced adverse selection |
| Customer experience | Clear decline/refer explanations; fewer repeat data entry |
| Operational efficiency | ≥ 60% of standard motor applications on STP |

---

## 2. Target Architecture (Aligned to Research Diagram)

Phoenix adopts the **8-stage architecture** documented in `Research/WhatsApp Image 2026-05-21 at 6.32.21 PM.jpeg`:

### Stage 1 — Input Sources
- Digital application (web, mobile, broker portal)
- ID documents, driver's licence, vehicle registration
- Broker submissions, historical Phoenix policy & claims
- Optional: credit bureau, industry fraud databases (where lawful)

### Stage 2 — Document Intelligence Layer
- OCR for scans and photos
- Classification (ID vs. proof of residence vs. vehicle docs)
- Entity extraction (name, ID number, VIN, sum insured)
- Validation (format checks, duplicate detection)
- Language normalization (English, Afrikaans, local formats)

### Stage 3 — AI Decision Engine (Phoenix Core IP)
| Component | Function |
|-----------|----------|
| Customer profile analyzer | Demographics, licence history, prior cover |
| Claims history service | Internal claims + external where available |
| Risk indicator engine | Territory, vehicle class, usage, NCB |
| Anomaly / fraud detector | Rules + ML (DataRobot-trained models) |
| Risk scorer | 0–100 score with explanation payload |
| Pricing recommender | Technical premium + commercial loadings |
| Rules + ML orchestration | Business rules override ML where required |

### Stage 4 — Human-in-the-Loop
| Risk band | Action |
|-----------|--------|
| **Low** (e.g. score < 30) | Straight-through processing → bind |
| **Medium** (30–69) | Underwriter review queue with AI insights |
| **High** (≥ 70) | Mandatory review; possible fraud investigation |
| **Exceptions** | Missing data, policy exceptions, regulatory holds |

### Stage 5 — Core Workflow
- Quote generation → acceptance → policy issuance
- Premium adjustment communications
- Decline/refer letters with explainable reasons

### Stage 6 — Enterprise Integration
- Existing **Policy Admin System** (API)
- Claims management, CRM, finance/ERP
- SMS, email, WhatsApp notifications
- Broker portal + API gateway

### Stage 7 — Analytics & Governance
- Underwriting KPI dashboards
- Fraud trend analytics, loss ratio by segment
- Model drift detection, version control
- POPIA-aligned data privacy, RBAC, audit logs

### Stage 8 — Outcomes
- Faster turnaround, lower fraud, accurate pricing, improved CX, profitability

### Foundation & Feedback Loop
- Secure data lake (Azure/AWS or hybrid)
- ETL pipelines, MDM, data quality rules
- Continuous learning: outcomes → retrain models quarterly

---

## 3. Motor Underwriting Workflow (Phoenix)

```mermaid
flowchart TD
    A[Customer / Broker Submits Motor Application] --> B[Document Intelligence]
    B --> C[Unified Customer & Vehicle Record]
    C --> D[Internal Claims & Policy Lookup]
    D --> E[Risk Indicator Calculation]
    E --> F[ML Risk Score + Fraud Flags]
    F --> G[Premium Recommendation Engine]
    G --> H{Risk Band}
    H -->|Low| I[STP: Auto-Accept & Bind]
    H -->|Medium| J[Underwriter Workbench]
    H -->|High| K[Fraud / SIU Review]
    J --> L[Approve / Adjust / Decline]
    K --> L
    I --> M[Policy Issued + Customer Notification]
    L --> M
    M --> N[Analytics & Model Feedback]
```

### Detailed Steps

1. **Capture** — Structured form + document upload (mobile-first for SA market).
2. **Validate** — Required fields, ID format, vehicle VIN/reg consistency.
3. **Enrich** — Geocode risk territory; vehicle valuation; prior Phoenix relationship.
4. **Score** — Composite risk score from rules + ML; fraud pattern flags.
5. **Price** — Actuarial base rate × risk factors × loadings; floor/ceiling guardrails.
6. **Route** — STP, underwriter, or investigation per thresholds (configurable by product).
7. **Decide** — Human override with mandatory reason codes for non-STP.
8. **Issue** — Push to PAS; trigger billing and customer comms.
9. **Learn** — Log features, score, decision, and eventual claims for model refresh.

---

## 4. Build vs Buy Strategy

### Phase 1 — Foundation (Months 1–4)
| Item | Approach |
|------|----------|
| Data lake + pipelines | **Build** on cloud |
| Document OCR | **Buy/integrate** (Azure AI, Google Doc AI, or similar) |
| Rules engine | **Build** (configurable business rules) |
| Risk score MVP | **Build** with **DataRobot** or open-source ML |
| Fraud screening | **Buy** — evaluate **FRISS** or **Shift** pilot |
| PAS integration | **Build** APIs to existing Phoenix systems |

### Phase 2 — Scale (Months 5–9)
| Item | Approach |
|------|----------|
| Pricing optimization | Evaluate **Earnix** vs. internal actuarial platform |
| Underwriter workbench UI | **Build** (unified dashboard) |
| STP expansion | Increase automation threshold with governance approval |
| Broker portal | **Build** embedded quote + status |

### Phase 3 — Maturity (Months 10–18)
| Item | Approach |
|------|----------|
| Full analytics & drift program | **Build** |
| Cross-line expansion (home, commercial) | **Build** on same platform |
| Optional core modernization | Assess Guidewire/Duck Creek only if PAS limits growth |

---

## 5. What We Learn from Each Benchmark

| Vendor | Phoenix Takeaway |
|--------|------------------|
| **FRISS** | Real-time trust screening with explanations before bind |
| **Shift** | IDN-style network data where legal; agentic investigation support |
| **Guidewire** | Event-driven underwriting agents (ingest → triage → clear → bind) |
| **Duck Creek** | Embed AI in workflow; formal AI Risk Assessment per feature |
| **Earnix** | Never separate pricing from underwriting decision |
| **hx** | Governed Python pricing; portfolio feedback loop |
| **DataRobot** | Exposure/offset modeling; deploy APIs; prediction explanations |

---

## 6. Compliance & Ethics (South Africa)

- **POPIA:** Lawful processing, consent, data minimization, breach procedures
- **FAIS / TCF:** Treating customers fairly; clear communication of declines
- **Fairness:** Monitor score impact across demographics; document overrides
- **Explainability:** Every non-STP decision includes top risk drivers
- **Audit:** Immutable log of model version, inputs hash, score, approver ID

---

## 7. Technology Stack (Recommended)

| Layer | Technology Options |
|-------|-------------------|
| API | REST/GraphQL (.NET or Node) |
| ML | DataRobot or Python (scikit-learn, XGBoost) + MLflow |
| Rules | Drools, custom YAML engine, or cloud rules service |
| Data | PostgreSQL + S3/Blob data lake |
| OCR | Azure Form Recognizer / AWS Textract |
| Integration | Enterprise service bus or iPaaS |
| Monitoring | Grafana, model drift alerts |
| UI | React underwriter workbench |

---

## 8. Success Criteria & Pilot Design

### Pilot Scope
- **Product:** Private motor comprehensive (single vehicle)
- **Channel:** Direct digital + one broker partner
- **Volume:** 500 applications over 90 days
- **Success:** STP ≥ 40%, zero regulatory complaints, underwriter time −30%

### Go/No-Go Gates
1. Model AUC / Gini meets actuarial sign-off
2. Explainability reviewed by compliance
3. PAS integration stable in UAT
4. Fraud pilot shows measurable flag precision

---

## 9. Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Poor data quality | MDM project; mandatory field validation |
| Over-automation | Conservative STP threshold; phased increase |
| Regulatory challenge | Legal review of score factors; fairness testing |
| Vendor lock-in | Abstract scoring behind Phoenix API |
| Change resistance | Underwriter co-design; override always available |

---

## 10. Next Steps

1. Approve Phase 1 budget and steering committee
2. Inventory PAS APIs and historical motor claims extract
3. Issue RFP for FRISS vs. Shift fraud/trust pilot
4. Stand up data lake and document intelligence POC
5. Train baseline risk model on 3+ years of motor data
6. Design underwriter workbench wireframes
7. Define STP thresholds with actuarial and compliance sign-off

---

*Document owner: Phoenix Assurance Digital & Underwriting*  
*Version: 1.0 | Date: 2026-05-23*
