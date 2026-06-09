# Phoenix Motor Underwriting API

Backend for **Use Case 1: AI Risk Assessment in Motor Underwriting**, aligned with `Plan/Phoenix_AI_Motor_Underwriting_Approach.md`.

## Stack

| Layer | Technology |
|-------|------------|
| API | **FastAPI** + Uvicorn |
| Data | **SQLAlchemy** (async) + SQLite (dev) |
| AI / rules | Python services (risk, fraud, pricing) — Phase 1 |
| Auth | API key header (`X-API-Key`) |

**Not used in Phase 1:** LangChain, LangGraph (deterministic pipeline; can add agentic layer in Phase 2).

## Architecture mapping

| Plan stage | Backend module |
|------------|----------------|
| 1 Input | `POST /api/v1/applications` |
| 2 Document intelligence | `POST /api/v1/applications/{id}/documents` |
| 3 AI decision engine | `services/risk_engine`, `fraud_detector`, `pricing_engine` |
| 4 Human-in-the-loop | `GET/POST /api/v1/workbench/*` |
| 5 Core workflow | `underwriting_pipeline` + `pas_integration` |
| 6 Enterprise integration | PAS stub (`pas_integration.py`) |
| 7 Analytics | `GET /api/v1/analytics/kpis` |

## Quick start

```powershell
cd "D:\Internship\Phoenix-assurance-South_Africa-\Backend"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python scripts\seed_demo.py
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- **Swagger UI:** http://localhost:8000/docs  
- **Health:** http://localhost:8000/api/v1/health  

## API overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/applications` | Submit motor application |
| GET | `/api/v1/applications` | List applications |
| GET | `/api/v1/applications/{id}` | Application + assessment |
| POST | `/api/v1/applications/{id}/documents` | Upload doc (mock OCR) |
| POST | `/api/v1/applications/{id}/assess` | Run full underwriting pipeline |
| GET | `/api/v1/workbench/queue` | Underwriter / SIU queue |
| POST | `/api/v1/workbench/{id}/decide` | Approve / decline / refer |
| GET | `/api/v1/analytics/kpis` | Dashboard KPIs |

## Example: submit and assess

```bash
curl -X POST http://localhost:8000/api/v1/applications \
  -H "Content-Type: application/json" \
  -H "X-API-Key: phoenix-dev-key-change-me" \
  -d '{
    "id_number": "9001015800085",
    "first_name": "Thabo",
    "last_name": "Mokoena",
    "province": "Gauteng",
    "city": "Johannesburg",
    "licence_years": 10,
    "prior_claims_count": 0,
    "ncb_years": 4,
    "vehicle_make": "Toyota",
    "vehicle_model": "Hilux",
    "vehicle_year": 2021,
    "vehicle_reg": "CA999888",
    "sum_insured": 450000,
    "popia_consent": true
  }'
```

Use returned `id` in:

```bash
curl -X POST http://localhost:8000/api/v1/applications/{id}/assess \
  -H "X-API-Key: phoenix-dev-key-change-me"
```

## Risk routing (configurable via `.env`)

| Score | Band | Action |
|-------|------|--------|
| &lt; 30 | Low | STP → auto-bind (mock PAS) |
| 30–69 | Medium | Underwriter queue |
| ≥ 70 | High | Fraud / investigation queue |

## Project structure

```
Backend/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── api/routes/
│   ├── core/
│   ├── models/
│   ├── schemas/
│   └── services/
├── scripts/seed_demo.py
├── requirements.txt
└── .env.example
```

## Production notes

- Set `DATABASE_URL` to PostgreSQL (`postgresql+asyncpg://...`)
- Set `DEBUG=false` and a strong `API_KEY`
- Replace `mock_extract_document` with Azure/AWS OCR
- Connect `pas_integration` and optional FRISS/Shift APIs
