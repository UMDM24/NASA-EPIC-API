import httpx
from fastapi import HTTPException
from app.appsettings import settings

class NasaClient:
    @staticmethod
    async def get_data(endpoint: str):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(f"{settings.NASA_API_BASE_URL}/{endpoint}", timeout=15.0)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                raise HTTPException(status_code=e.response.status_code, detail="Error en servidor de NASA")
            except Exception:
                raise HTTPException(status_code=503, detail="Servicio de NASA no disponible")