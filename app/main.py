from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.battery.routers import battery_router
from app.device.routers import device_router

"""
Главная точка входа в приложение FastAPI.
--инициализирует приложение и origins.
--подключает отдачу статических файлов (/frontend).
--подключает маршруты (routers).
"""

app = FastAPI(
    title="Battery Monitor API",
    docs_url=f"/docs",
)

origins = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

app.mount("/frontend", StaticFiles(directory="frontend", html=True), name="frontend")

app.include_router(device_router)
app.include_router(battery_router)
