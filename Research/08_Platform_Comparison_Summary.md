# Platform Comparison Summary — Use Case 1 (Motor AI Risk Assessment)

## Comparison Matrix

| Criterion | FRISS | Shift | Guidewire | Duck Creek | Earnix | hx | DataRobot |
|-----------|-------|-------|-----------|------------|--------|-----|-----------|
| **Primary role** | Trust / fraud screening | AI decisioning overlay | Full core + UW + pricing | Core + agentic AI | Pricing + UW rules | UW decision + pricing | ML platform |
| **Risk scoring** | ★★★★★ | ★★★★★ | ★★★★ | ★★★★ | ★★★★ | ★★★★ | ★★★★ (build) |
| **Premium pricing** | ★★ | ★★ | ★★★★★ | ★★★★ | ★★★★★ | ★★★★★ | ★★★★ (build) |
| **Fraud / patterns** | ★★★★★ | ★★★★★ | ★★★ (via partners) | ★★★★ | ★★ | ★★★ | ★★★★ (build) |
| **STP underwriting** | ★★★★★ | ★★★★ | ★★★★ | ★★★★ | ★★★★★ | ★★★ | ★★★ (build) |
| **Explainability** | ★★★★★ | ★★★★★ | ★★★★ | ★★★★ | ★★★★ | ★★★★★ | ★★★★★ |
| **Core PAS** | ✗ | ✗ | ★★★★★ | ★★★★★ | ✗ | ✗ | ✗ |
| **Time to value (Phoenix)** | Medium (integrate) | Medium | Long (transform) | Long | Medium | Medium–Long | Medium (build) |
| **Fit for African motor insurer** | High (layer) | High (layer) | Reference / aspirational | Reference / aspirational | High (pricing) | Medium (if commercial) | High (if building own AI) |

## Workflow Pattern Summary

| Platform | Workflow in One Line |
|----------|---------------------|
| **FRISS** | Application → enrich → FRISS Score → STP/review/reject → explain → bind |
| **Shift** | Event → IDN enrich → AI score + explain → triage → case or STP → core API |
| **Guidewire** | Submission → AI ingest/triage/clear → partner screen → PricingCenter rate → bind |
| **Duck Creek** | Quote → agentic intake/triage → intelligence score → FRISS optional → rate → bind |
| **Earnix** | Data → UW rules + price models → simulate → deploy API → monitor |
| **hx** | Submission → AI ingest → triage → Python price → decision rules → portfolio feedback |
| **DataRobot** | Train ML → deploy API → score at quote → BRMS thresholds → PAS action |

## Recommended Layering for Phoenix (Hybrid)

Phoenix does not need to replicate a single vendor end-to-end. A **pragmatic stack** aligned to the architecture diagram:

```mermaid
flowchart TB
    subgraph inputs [Stage 1-2]
        A[Applications & Documents]
        B[OCR / Extraction Layer]
    end
    subgraph decision [Stage 3]
        C[Risk & Fraud Scoring]
        D[Pricing Engine]
    end
    subgraph hitl [Stage 4]
        E[STP vs Underwriter]
    end
    subgraph core [Stage 5-6]
        F[PAS / Claims / CRM]
    end
    A --> B --> C
    B --> C
    C --> D
    C --> E
    D --> E
    E --> F
```

| Phoenix Layer | Buy vs Build | Benchmark Vendor |
|---------------|--------------|------------------|
| Document intelligence | Build or integrate | Shift (docs), Guidewire ingestion agents |
| Fraud / trust gate | Buy integrate | **FRISS** or **Shift** |
| Risk score (motor) | Build | **DataRobot** patterns |
| Premium price | Buy or build | **Earnix** or internal actuarial + DataRobot |
| Core workflow | Existing PAS | Guidewire/Duck Creek as **reference** |
| Governance | Build (mandatory) | Duck Creek RAI, Guidewire XAI patterns |

## Cost–Capability Positioning

| Tier | Vendors | Phoenix Strategy |
|------|---------|------------------|
| **Decision overlay** | FRISS, Shift | Phase 1 pilot for trust screening |
| **Pricing & UW rules** | Earnix | Phase 2 if pricing modernization needed |
| **Full core replacement** | Guidewire, Duck Creek | Long-term; not required for MVP |
| **Custom ML** | DataRobot | Core of Phoenix-owned IP |
| **Specialty pricing** | hx | Only if commercial/specialty motor expands |

---

*See individual platform files 01–07 for detailed workflows.*
