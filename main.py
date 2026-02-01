from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.controllers import epic_controller

app = FastAPI(title="NASA EPIC API Wrapper")


@app.exception_handler(Exception)
async def custom_global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"error": "Error Interno del Servidor", "detail": str(exc)}
    )

@app.get("/", tags=["General"])
async def read_root():
    return {
        "message": "Bienvenido a la API de visualización terrestre de la NASA",
        "endpoints_disponibles": ["/last-week", "/range", "/lunar-transits"]
    }

app.include_router(epic_controller.router, prefix="/api/v1")