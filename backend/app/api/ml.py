from fastapi import APIRouter
from pydantic import BaseModel
from app.services import ml_service

router = APIRouter()


class ChurnRequest(BaseModel):
    features: dict


class SalesRequest(BaseModel):
    features: dict


@router.post("/churn")
async def predict_churn(req: ChurnRequest):
    pred = ml_service.predict_churn(req.features)
    return {"churn_probability": pred}


@router.post("/sales")
async def predict_sales(req: SalesRequest):
    val = ml_service.predict_sales(req.features)
    return {"forecast": val}
