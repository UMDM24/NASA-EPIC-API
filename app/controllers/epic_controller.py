from fastapi import APIRouter, Query, HTTPException
from datetime import datetime, date, timedelta
from app.services.epic_service import EpicService

router = APIRouter()

@router.get("/last-week")
async def get_last_week():
    end = datetime.now()
    start = end - timedelta(days=7)
    return await EpicService.fetch_range(start, end)

@router.get("/range")
async def get_custom_range(
    start_date: date = Query(..., description="Formato YYYY-MM-DD"),
    end_date: date = Query(..., description="Formato YYYY-MM-DD")
):
    if start_date > end_date:
        raise HTTPException(status_code=400, detail="La fecha de inicio no puede ser mayor a la de fin")
    
    
    if (end_date - start_date).days > 31:
        raise HTTPException(status_code=400, detail="El rango máximo permitido es de 31 días")
        
    return await EpicService.fetch_range(datetime.combine(start_date, datetime.min.time()), 
                                         datetime.combine(end_date, datetime.min.time()))


@router.get("/lunar-transits")
async def get_lunar_events():
    return {"message": "Funcionalidad para detectar tránsitos lunares basándose en dscovr_j2000_position"}