# Phoenix Assurance — Technical Approach Documentation

**Use Case 1: AI Risk Assessment in Motor Underwriting**

| Field | Value |
|-------|-------|
| Version | 1.0 |
| Date | May 2026 |
| Owner | Phoenix Assurance Digital & Underwriting |
| Status | Phase 1 — Foundation (implemented) |

---

## 1. Executive summary

Phoenix Assurance South Africa is implementing an **AI-powered motor underwriting platform** that scores risk, detects fraud patterns, recommends premium pricing, and routes applications to straight-through processing (STP) or human review. The solution follows an **eight-stage architecture** (inputs → document intelligence → AI decision engine → human-in-the-loop → core workflow → integration → analytics → outcomes) with a secure data foundation and continuous learning loop.

**Implementation status:** A working **Phase 1 MVP** exists:

| Component | Path | Stack |
|-----------|------|-------|
| Backend API | `Backend/` | FastAPI, SQLAlchemy, SQLite/PostgreSQL |
| Frontend UI | `Frontend/` | Vite, React, TypeScript, Tailwind |
| Business plan | `Plan/` | Strategy & phasing |
| Platform research | `Research/` | Benchmark vendor workflows |
| Formal report | `Document/` | LaTeX PDF |

**Design principle:** Own core decisioning IP (risk score, pricing, routing); integrate best-of-breed for fraud (FRISS/Shift), OCR, and PAS in later phases.

---

## 2. Problem statement

When a customer applies for motor insurance, Phoenix must:

1. Validate applicant and vehicle data (including SA ID, POPIA consent)
2. Enrich with internal claims/policy history
3. Compute a composite **risk score (0–100)** with **explainability**
4. Detect **fraud / misrepresentation** signals
5. Recommend **technical and commercial premium** (ZAR)
6. **Route** to STP bind, underwriter review, or fraud investigation
7. **Audit** every decision for compliance and model governance

Target KPIs (pilot): median quote &lt; 2 minutes for STP; ≥ 40% STP rate; zero regulatory complaints; 30% reduction in underwriter handling time.

---

## 3. Target architecture

### 3.1 Eight-stage model

```mermaid
flowchart LR
    S1[1. Input Sources] --> S2[2. Document Intelligence]
    S2 --> S3[3. AI Decision Engine]
    S3 --> S4[4. Human-in-the-Loop]
    S4 --> S5[5. Core Workflow]
    S5 --> S6[6. Enterprise Integration]
    S6 --> S7[7. Analytics & Governance]
    S7 --> S8[8. Business Outcomes]
    S7 -.->|Feedback| S3
    DF[(Data Foundation)] --- S1
    DF --- S3
    DF --- S7
```

### 3.2 Stage-to-implementation mapping

| Stage | Capability | Phase 1 implementation | Future |
|-------|------------|------------------------|--------|
| 1 | Input sources | `POST /api/v1/applications` | Broker portal, mobile SDK |
| 2 | Document intelligence | Mock OCR stub | Azure/AWS OCR |
| 3 | AI decision engine | Python services (rules + scoring) | ML models, DataRobot, Earnix |
| 4 | Human-in-the-loop | Workbench API + UI | SIU case management |
| 5 | Core workflow | STP bind via PAS stub | Live PolicyCenter |
| 6 | Enterprise integration | REST API, PAS mock | CRM, WhatsApp, ERP |
| 7 | Analytics & governance | KPI endpoint, audit logs | Grafana, drift detection |
| 8 | Outcomes | Dashboard metrics | Portfolio steering |

---

## 4. Technology stack

### 4.1 Backend

| Layer | Technology | Rationale |
|-------|------------|-----------|
| API framework | **FastAPI** | Async, OpenAPI/Swagger, type-safe |
| ORM | **SQLAlchemy 2.x** (async) | Mature, PostgreSQL-ready |
| Validation | **Pydantic v2** | Request/response schemas |
| Database (dev) | **SQLite** + aiosqlite | Zero-config local dev |
| Database (prod) | **PostgreSQL** | Enterprise standard |
| Auth (Phase 1) | API key header (`X-API-Key`) | Simple; replace with OAuth2/JWT |
| Server | **Uvicorn** | ASGI production server |

**Not used in Phase 1:** LangChain, LangGraph — the pipeline is **deterministic orchestration** (`underwriting_pipeline.py`). Agentic layers may be added in Phase 2 for investigation assistance.

### 4.2 Frontend

| Layer | Technology | Rationale |
|-------|------------|-----------|
| Build tool | **Vite 6** | Fast HMR, proxy to API |
| UI library | **React 18** + TypeScript | Industry standard |
| Routing | **React Router 6** | SPA navigation |
| Data fetching | **TanStack Query** | Caching, refetch, loading states |
| Styling | **Tailwind CSS 3** | Utility-first; matches revenue-navigator UX |
| Motion | **Framer Motion** | Dashboard card animations |
| Notifications | **Sonner** | Toast feedback |
| Icons | **Lucide React** | Consistent icon set |

**UI/UX reference:** `Renewal-Upsell-Advisor/revenue-navigator` — neo-brutalist cards, black borders, offset shadows, collapsible sidebar.

### 4.3 AI / decisioning (Phase 1)

| Component | Approach |
|-----------|----------|
| Risk scoring | Weighted composite of territory, experience, claims, mileage, NCB, fraud |
| Fraud detection | Rule-based signals (Phase 1); FRISS/Shift integration planned |
| Pricing | Actuarial base rate × risk multipliers × commercial loadings |
| Routing | Configurable thresholds (`RISK_THRESHOLD_STP`, `RISK_THRESHOLD_INVESTIGATION`) |
| Explainability | JSON array of factors with impact and weight per assessment |

---

## 5. Backend technical design

### 5.1 Project structure

```
Backend/
├── app/
│   ├── main.py                 # FastAPI app, CORS, lifespan
│   ├── config.py               # Settings from .env
│   ├── api/
│   │   ├── router.py           # /api/v1 mount
│   │   ├── deps.py             # Shared DB lookups
│   │   └── routes/
│   │       ├── health.py
│   │       ├── applications.py # CRUD, documents, assess
│   │       ├── workbench.py    # Queue + decisions
│   │       └── analytics.py    # KPIs
│   ├── core/
│   │   ├── database.py         # Async engine, sessions
│   │   └── security.py         # API key verification
│   ├── models/
│   │   ├── entities.py         # SQLAlchemy tables
│   │   └── enums.py            # Status, routing, decisions
│   ├── schemas/                # Pydantic DTOs
│   └── services/               # Business logic (Stages 2–5)
│       ├── validation.py
│       ├── document_intelligence.py
│       ├── claims_history.py
│       ├── fraud_detector.py
│       ├── risk_engine.py
│       ├── pricing_engine.py
│       ├── routing.py
│       ├── underwriting_pipeline.py  # Orchestrator
│       ├── pas_integration.py
│       └── audit.py
├── scripts/seed_demo.py
├── requirements.txt
└── .env.example
```

### 5.2 Underwriting pipeline (core workflow)

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Validation
    participant Claims
    participant Risk
    participant Fraud
    participant Price
    participant Route
    participant PAS
    participant DB

    Client->>API: POST /applications/{id}/assess
    API->>Validation: validate_application()
    Validation->>Claims: lookup_customer_history()
    Claims->>Risk: compute_risk_indicators()
    Risk->>Fraud: detect_fraud_signals()
    Fraud->>Risk: compute_risk_score()
    Risk->>Price: calculate_premium()
    Price->>Route: route_application()
    alt STP (score < 30)
        Route->>PAS: issue_policy_to_pas()
        PAS->>DB: status = issued
    else Review / Investigation
        Route->>DB: status = pending_review / pending_investigation
    end
    API->>DB: audit_log + risk_assessment
    API->>Client: RiskAssessmentResponse
```

**Orchestrator:** `app/services/underwriting_pipeline.py` → `run_assessment()`

**Input integrity:** SHA-256 hash of application payload stored on each assessment for audit (`input_hash`).

### 5.3 Data model

| Table | Purpose |
|-------|---------|
| `motor_applications` | Applicant, vehicle, channel, status |
| `application_documents` | Uploaded docs + extracted JSON |
| `risk_assessments` | Score, band, routing, premium, explanations, model version |
| `underwriter_decisions` | Approve/decline/refer with reason codes |
| `audit_logs` | Immutable event trail |

### 5.4 Risk routing logic

Configurable via `.env`:

| Condition | Risk band | Routing action | Application status |
|-----------|-----------|----------------|-------------------|
| `risk_score < 30` (default) | Low | `stp_bind` | `issued` (via PAS) |
| `30 ≤ score < 70` | Medium | `underwriter_review` | `pending_review` |
| `score ≥ 70` OR `fraud_score ≥ 60` OR ≥3 fraud flags | High | `fraud_investigation` | `pending_investigation` |

### 5.5 REST API summary

Base URL: `http://localhost:8000/api/v1`  
Auth: Header `X-API-Key: <API_KEY>`  
OpenAPI: `http://localhost:8000/docs`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Service health |
| POST | `/applications` | Create motor application |
| GET | `/applications` | List applications |
| GET | `/applications/{id}` | Detail + assessment |
| POST | `/applications/{id}/documents` | Upload document (multipart) |
| POST | `/applications/{id}/assess` | Run full pipeline |
| GET | `/workbench/queue` | Review queue |
| POST | `/workbench/{id}/decide` | Underwriter decision |
| GET | `/analytics/kpis` | Dashboard KPIs |

### 5.6 Configuration

See `Backend/.env.example`:

```env
DATABASE_URL=sqlite+aiosqlite:///./phoenix_underwriting.db
RISK_THRESHOLD_STP=30
RISK_THRESHOLD_INVESTIGATION=70
MODEL_VERSION=risk-motor-v1.0.0
PRICING_MODEL_VERSION=pricing-motor-v1.0.0
API_KEY=phoenix-dev-key-change-me
FRISS_API_URL=          # Phase 2
PAS_API_URL=            # Phase 2
```

---

## 6. Frontend technical design

### 6.1 Project structure

```
Frontend/
├── src/
│   ├── App.tsx                 # Routes + QueryClient
│   ├── components/
│   │   ├── layout/             # AppLayout, AppSidebar, TopBar
│   │   └── ui/                 # Button, Card, MetricCard, PageHeader
│   ├── contexts/               # SidebarContext
│   ├── lib/
│   │   ├── api/client.ts       # Typed API client
│   │   └── utils.ts            # cn(), formatZar()
│   └── pages/                  # Dashboard, Applications, Workbench, etc.
├── vite.config.ts              # Proxy /api → :8000
└── tailwind.config.ts
```

### 6.2 Routes

| Path | Component | Backend calls |
|------|-----------|---------------|
| `/` | Landing | — |
| `/app` | Dashboard | `GET /analytics/kpis` |
| `/app/applications` | Applications | `GET /applications` |
| `/app/applications/new` | NewApplication | `POST /applications`, `POST .../assess` |
| `/app/applications/:id` | ApplicationDetail | `GET /applications/{id}` |
| `/app/workbench` | Workbench | `GET /workbench/queue`, `POST .../decide` |
| `/app/analytics` | Analytics | `GET /analytics/kpis` |

### 6.3 API integration

- Development: Vite proxy forwards `/api/*` to `http://127.0.0.1:8000`
- API key: `VITE_API_KEY` in `.env` (default matches backend dev key)
- Error handling: TanStack Query + Sonner toasts

---

## 7. Security, compliance, and governance

### 7.1 South African regulatory alignment

| Requirement | Technical control |
|-------------|-------------------|
| **POPIA** | Mandatory `popia_consent` on create; data minimization in schemas |
| **TCF / FAIS** | Decline/refer with `reason_code`; explanations on assessment |
| **Fairness** | Explainability payload per score; future bias monitoring |
| **Audit** | `audit_logs` table; model version + input hash per assessment |

### 7.2 Security (Phase 1 → production)

| Area | Phase 1 | Production target |
|------|---------|-------------------|
| Authentication | API key | OAuth2 / JWT + RBAC |
| Transport | HTTP (dev) | HTTPS/TLS |
| Secrets | `.env` | Azure Key Vault / AWS Secrets Manager |
| CORS | Open in debug | Restricted origins |
| ID validation | Luhn-style SA ID (relaxed in debug) | Strict + document match |

---

## 8. Deployment architecture

### 8.1 Local development

```powershell
# Terminal 1 — Backend
cd Backend
pip install -r requirements.txt
python scripts/seed_demo.py    # optional demo data
uvicorn app.main:app --reload --port 8000

# Terminal 2 — Frontend
cd Frontend
npm install
npm run dev                    # http://localhost:5173
```

### 8.2 Recommended production topology

```mermaid
flowchart TB
    subgraph clients [Clients]
        WEB[Web / Broker Portal]
    end
    subgraph edge [Edge]
        CDN[CDN / Static Web App]
        GW[API Gateway / WAF]
    end
    subgraph app [Application Tier]
        FE[Frontend static build]
        BE[FastAPI containers]
    end
    subgraph data [Data Tier]
        PG[(PostgreSQL)]
        LAKE[(Data Lake / Blob)]
    end
    subgraph external [External]
        PAS[Policy Admin System]
        FRISS[FRISS / Shift]
        OCR[Document OCR]
    end
    WEB --> CDN
    CDN --> FE
    WEB --> GW
    GW --> BE
    BE --> PG
    BE --> PAS
    BE --> FRISS
    BE --> OCR
    BE --> LAKE
```

| Component | Suggested platform |
|-----------|-------------------|
| Frontend | Azure Static Web Apps / S3 + CloudFront |
| Backend | Azure App Service / AWS ECS / Kubernetes |
| Database | Azure Database for PostgreSQL |
| Secrets | Key Vault |
| Monitoring | Application Insights / Datadog |

---

## 9. Phased delivery roadmap

### Phase 1 — Foundation (Months 1–4) ✅ MVP

- [x] FastAPI underwriting API
- [x] Rule-based risk, fraud, pricing engines
- [x] STP routing + workbench
- [x] Audit logging + KPIs
- [x] React workbench UI
- [ ] PostgreSQL migration
- [ ] Real OCR integration

### Phase 2 — Scale (Months 5–9)

- FRISS or Shift fraud pilot
- Earnix or internal pricing optimization
- Underwriter workbench enhancements
- Broker portal embedding
- OAuth2 authentication

### Phase 3 — Maturity (Months 10–18)

- Model drift monitoring + quarterly retrain
- Data lake + ETL
- Cross-line expansion (home, commercial)
- Optional LangGraph agents for investigation
- Core PAS modernization assessment

---

## 10. Integration points (future)

| System | Interface | Purpose |
|--------|-----------|---------|
| **PAS** | REST webhook | Policy bind, endorsements |
| **FRISS** | REST (PolicyCenter pattern) | Trust score at quote |
| **Shift** | REST + IDN | Fraud network signals |
| **Earnix** | REST | Combined pricing + UW rules |
| **OCR** | Azure Form Recognizer | ID, licence, registration |
| **CRM** | REST | Customer comms |
| **WhatsApp** | Business API | Status notifications |

All external calls should sit **behind adapter modules** (e.g. `pas_integration.py`, future `friss_integration.py`) to avoid vendor lock-in at the API surface.

---

## 11. Testing strategy

| Level | Scope | Tooling |
|-------|-------|---------|
| Unit | Validation, scoring, pricing, routing | pytest |
| Integration | API routes + DB | pytest + httpx AsyncClient |
| E2E | Submit → assess → workbench → bind | Playwright / manual via UI |
| Actuarial | Score distribution, premium bands | Jupyter + historical book |
| Compliance | Explainability review | Manual sign-off checklist |

**Seed script:** `Backend/scripts/seed_demo.py` — three profiles (low / medium / high risk).

---

## 12. Document map

| Document | Location |
|----------|----------|
| This technical approach | `Document/Technical_Approach_Documentation.md` |
| Business / strategy approach | `Plan/Phoenix_AI_Motor_Underwriting_Approach.md` |
| Platform benchmark research | `Research/01–08_*.md` |
| LaTeX consolidated report | `Document/main.tex` → `main.pdf` |
| Backend README | `Backend/README.md` |
| Frontend README | `Frontend/README.md` |

---

## 13. Glossary

| Term | Definition |
|------|------------|
| **STP** | Straight-through processing — auto-bind without human touch |
| **NCB** | No-claims bonus |
| **PAS** | Policy Administration System |
| **SIU** | Special Investigation Unit |
| **POPIA** | Protection of Personal Information Act (South Africa) |
| **TCF** | Treating Customers Fairly |

---

*End of document — Phoenix Assurance South Africa, Use Case 1*
