from fastapi import APIRouter
from pydantic import BaseModel
from app.services.rag_service import upsert_documents, search

router = APIRouter()


class Doc(BaseModel):
    id: str
    text: str


class Query(BaseModel):
    q: str


@router.post("/upsert")
async def upsert(docs: list[Doc]):
    upsert_documents(docs)
    return {"status": "ok"}


@router.post("/search")
async def do_search(q: Query):
    results = search(q.q, top_k=5)
    return {"results": results}
