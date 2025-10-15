from typing import List

from sqlalchemy import select, insert, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from starlette import status

from app.battery import schemas
from app import models
from app.config import settings
from app.device.crud import get_device
from app.device.schemas import ResponseSchema

"""
Бизнес-логика взаимодействия с базой данных.
Содержит CRUD-функции для Battery.
Изолирует работу с БД от маршрутов API.
"""

async def create_battery(
        db: AsyncSession,
        battery_in: schemas.BatteryCreate
) -> ResponseSchema:
    if battery_in.device_id is not None:
        device = await get_device(db, battery_in.device_id)
        if not device:
            raise HTTPException(status_code=404, detail="Target device not found")
        if len(device.batteries) >= settings.MAX_BATTERIES_PER_DEVICE:
            raise HTTPException(status_code=400, detail=f"Device already has {settings.MAX_BATTERIES_PER_DEVICE} batteries")
    if battery_in.nominal_voltage <= 0:
        raise HTTPException(status_code=400, detail="Nominal voltage too small")
    if battery_in.remaining_capacity < 0:
        raise HTTPException(status_code=400, detail="Remaining capacity too small")

    stmt = insert(models.Battery).values({
        "name": battery_in.name,
        "nominal_voltage": battery_in.nominal_voltage,
        "remaining_capacity": battery_in.remaining_capacity,
        "service_life_months": battery_in.service_life_months,
        "device_id": battery_in.device_id,
    }).returning(models.Battery.id)

    await db.execute(stmt)

    await db.commit()
    return ResponseSchema(
        status_code=status.HTTP_201_CREATED,
        detail="battery created",
    )

async def get_battery(
        db: AsyncSession,
        battery_id: int
) -> schemas.BatteryOut:
    query = (
        select(models.Battery)
        .where(models.Battery.id == battery_id)
    )
    result = (await db.execute(query)).unique().scalar_one_or_none()
    return result

async def list_batteries(
        db: AsyncSession,
        skip: int = 0,
        limit: int = 100
) -> List[schemas.BatteryOut]:
    query = select(models.Battery).offset(skip).limit(limit)
    temp = await db.execute(query)
    result = temp.scalars().all()
    return result

async def update_battery(
        db: AsyncSession,
        battery_id: int,
        update_battery_data: schemas.BatteryUpdate
) -> ResponseSchema:
    battery = await get_battery(db, battery_id)
    if not battery:
        raise HTTPException(status_code=404, detail="Battery not found")
    if "device_id" in update_battery_data:
        if update_battery_data["device_id"] is not None:
            device = await get_device(db, update_battery_data["device_id"])
            if not device:
                raise HTTPException(status_code=404, detail="Target device not found")
            cnt = len(device.batteries)
            if battery.device_id != device.id and cnt >= settings.MAX_BATTERIES_PER_DEVICE:
                raise HTTPException(status_code=400, detail=f"Device already has {settings.MAX_BATTERIES_PER_DEVICE} batteries")
    if update_battery_data.nominal_voltage <= 0:
        raise HTTPException(status_code=400, detail="Nominal voltage too small")
    if update_battery_data.remaining_capacity < 0:
        raise HTTPException(status_code=400, detail="Remaining capacity too small")

    stmt = (
        update(models.Battery)
        .values({
            "name": update_battery_data.name,
            "nominal_voltage": update_battery_data.nominal_voltage,
            "remaining_capacity": update_battery_data.remaining_capacity,
            "service_life_months": update_battery_data.service_life_months,
            "device_id": update_battery_data.device_id,
        })
        .where(models.Battery.id == battery_id)
        .returning(models.Battery)
    )
    await db.execute(stmt)
    await db.commit()
    return ResponseSchema(
        status_code=status.HTTP_200_OK,
        detail="battery updated",
    )

async def delete_battery(
        db: AsyncSession,
        battery_id: int
) -> ResponseSchema:
    battery = await get_battery(db, battery_id)
    if not battery:
        raise HTTPException(status_code=404, detail="Battery not found")
    stmt = delete(models.Battery).where(models.Battery.id == battery_id)
    await db.execute(stmt)
    await db.commit()
    return ResponseSchema(
        status_code=status.HTTP_204_NO_CONTENT,
        detail="battery deleted",
    )
