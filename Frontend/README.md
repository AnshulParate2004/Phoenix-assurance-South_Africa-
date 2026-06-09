# Phoenix Motor Underwriting — Frontend

Vite + React UI styled after **revenue-navigator** (neo-brutalist cards, black borders, offset shadows, sidebar layout). Connects to the FastAPI backend via proxy.

## Run

**Terminal 1 — Backend**
```powershell
cd ..\Backend
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 — Frontend**
```powershell
cd Frontend
npm install
npm run dev
```

Open http://localhost:5173

## Pages

| Route | Purpose |
|-------|---------|
| `/` | Landing |
| `/app` | Dashboard KPIs |
| `/app/applications` | Application list |
| `/app/applications/new` | Submit + assess |
| `/app/applications/:id` | Detail + explainability |
| `/app/workbench` | Underwriter queue |
| `/app/analytics` | Governance KPIs |

## Design reference

UI patterns copied from `Renewal-Upsell-Advisor/revenue-navigator`:

- Collapsible sidebar + top bar
- `border-2 border-black` + `shadow-[4px_4px_0px_0px_rgba(0,0,0,1)]`
- Metric cards with framer-motion
- Phoenix orange primary (`--primary: 24 90% 48%`)
