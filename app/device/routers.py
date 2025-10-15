from fastapi import Depends, HTTPException, APIRouter
from typing import List, Annotated

from sqlalchemy.ext.asyncio import AsyncSession

from app.device import schemas, crud
from app.battery.crud import get_battery, update_battery
from app.battery.schemas import BatteryUpdate
from app.database import get_async_session
from app.device.schemas import ResponseSchema

"""
REST API маршруты для работы с устройствами (/devices).
Реализует:
--POST /devices — создать устройство
--GET /devices — получить список всех устройств
--GET /devices/{id} — получить устройство по ID
--PUT /devices/{id} — обновить устройство
--DELETE /devices/{id} — удалить устройство
--POST /{device_id}/attach/{battery_id} — подключить АКБ

Использует функции из crud.py и схемы из schemas.py.
"""

device_router = APIRouter(
    prefix="/devices",
    tags=["Device"],
)

@device_router.post(
    "/",
    response_model=ResponseSchema,
)
async def create_device(
        device_in: schemas.DeviceCreate,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> ResponseSchema:
    return await crud.create_device(db, device_in)

@device_router.get(
    "/",
    response_model=List[schemas.DeviceOut],
)
async def list_devices(
        db: Annotated[AsyncSession, Depends(get_async_session)],
        skip: int = 0,
        limit: int = 100,
) -> List[schemas.DeviceOut] | None:
    return await crud.list_devices(db, skip, limit)

@device_router.get(
    "/{device_id}",
    response_model=schemas.DeviceOut,
)
async def get_device(
        device_id: int,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> schemas.DeviceOut:
    device = await crud.get_device(db, device_id)
    if not device:
        raise HTTPException(404, "Device not found")
    return device

@device_router.put(
    "/{device_id}",
    response_model=ResponseSchema,
)
async def update_device(
        device_id: int,
        update_devise: schemas.DeviceUpdate,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> ResponseSchema:
    return await crud.update_device(db, device_id, update_devise)

@device_router.delete(
    "/{device_id}",
    response_model=ResponseSchema,
)
async def delete_device(
        device_id: int,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> ResponseSchema:
    return await crud.delete_device(db, device_id)

@device_router.post(
    "/{device_id}/attach/{battery_id}",
    response_model=ResponseSchema
)
async def attach_battery(
        device_id: int,
        battery_id: int,
        db: Annotated[AsyncSession, Depends(get_async_session)],
) -> ResponseSchema:
    battery = await get_battery(db, battery_id)
    if not battery:
        raise HTTPException(404, "Battery not found")
    return await update_battery(
        db,
        battery_id,
        BatteryUpdate(
            name=battery.name,
            nominal_voltage=battery.nominal_voltage,
            remaining_capacity=battery.remaining_capacity,
            service_life_months=battery.service_life_months,
            device_id=device_id
        )
    )
