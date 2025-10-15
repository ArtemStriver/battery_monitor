from fastapi import Depends, HTTPException, APIRouter
from typing import List, Annotated

from sqlalchemy.ext.asyncio import AsyncSession

from app.battery import schemas, crud
from app.database import get_async_session
from app.device.schemas import ResponseSchema

"""
REST API маршруты для работы с аккумуляторами (/batteries).
Реализует:
--POST /batteries — создать новую АКБ
--GET /batteries — список всех АКБ
--GET /batteries/{id} — получить АКБ по ID
--PUT /batteries/{id} — обновить данные АКБ
--DELETE /batteries/{id} — удалить АКБ
"""

battery_router = APIRouter(
    prefix="/batteries",
    tags=["Battery"],
)

@battery_router.post(
    "/",
    response_model=ResponseSchema,
)
async def create_battery(
        batt_in: schemas.BatteryCreate,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> ResponseSchema:
    return await crud.create_battery(db, batt_in)

@battery_router.get(
    "/",
    response_model=List[schemas.BatteryOut],
)
async def list_batteries(
        db: Annotated[AsyncSession, Depends(get_async_session)],
        skip: int = 0,
        limit: int = 100,
) -> List[schemas.BatteryOut]:
    return await crud.list_batteries(db, skip, limit)

@battery_router.get(
    "/{battery_id}",
    response_model=schemas.BatteryOut
)
async def get_battery(
        battery_id: int,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> schemas.BatteryOut:
    batt = await crud.get_battery(db, battery_id)
    if not batt:
        raise HTTPException(404, "Battery not found")
    return batt

@battery_router.put(
    "/{battery_id}",
    response_model=ResponseSchema
)
async def update_battery(
        battery_id: int,
        update_battery_data: schemas.BatteryUpdate,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> ResponseSchema:
    return await crud.update_battery(db, battery_id, update_battery_data)

@battery_router.delete(
    "/{battery_id}",
    response_model=ResponseSchema
)
async def delete_battery(
        battery_id: int,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> ResponseSchema:
    return await crud.delete_battery(db, battery_id)
