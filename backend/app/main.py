from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import ingest, chat, ml, rag
from app.services import ml_service
from app.services.analytics_service import load_dataset
from pathlib import Path

app = FastAPI(title="AI BI Copilot Backend")

allowed_origins = [
    "http://localhost:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:3001",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest.router)
app.include_router(chat.router)
app.include_router(ml.router, prefix="/predict")
app.include_router(rag.router, prefix="/rag")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.on_event("startup")
def on_startup():
    ml_service.ensure_models()
    default_dataset = Path(__file__).resolve().parents[1] / "data" / "retail_sales_dataset.csv"
    if default_dataset.exists():
        load_dataset(default_dataset)
