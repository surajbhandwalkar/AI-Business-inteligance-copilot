from fastapi import APIRouter
from fastapi import HTTPException
from pydantic import BaseModel
from app.services.analytics_service import is_analytics_query, answer_analytics_query
from app.services.rag_service import answer_query

router = APIRouter()


class ChatRequest(BaseModel):
    query: str


@router.post("/chat")
async def chat(req: ChatRequest):
    try:
        if is_analytics_query(req.query):
            ans = answer_analytics_query(req.query)
        else:
            ans = answer_query(req.query)
        return {"answer": ans}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
