# AI Business Intelligence Copilot — Backend

This backend is a FastAPI service with placeholder RAG and ML services.

Run locally (PostgreSQL):

1. Ensure Postgres is running and create a database/user or use an existing one.

2. Update `backend/.env` with your DB credentials, for example:

```env
POSTGRES_USER=alice
POSTGRES_PASSWORD=secret
POSTGRES_DB=ai_bi
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
DATABASE_URL=postgresql+asyncpg://alice:secret@localhost:5432/ai_bi
```

3. Run the service:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Endpoints:
- `GET /health` — health check
- `POST /ingest` — upload CSV file
- `POST /chat` — RAG chat query
- `POST /predict/churn` — churn prediction
- `POST /predict/sales` — sales forecast
# AI Business Intelligence Copilot — Backend

Minimal FastAPI starter. To run (recommended in a virtualenv):

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
