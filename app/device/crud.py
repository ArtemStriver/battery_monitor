from typing import List

from sqlalchemy import select, insert, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from fastapi import HTTPException
from starlette import status

from app.device import schemas
from app import models
from app.device.schemas import ResponseSchema, DeviceOut

"""
Бизнес-логика взаимодействия с базой данных.
Содержит CRUD-функции для Device.
Изолирует работу с БД от маршрутов API.
"""

async def create_device(
        db: AsyncSession,
        device_in: schemas.DeviceCreate
) -> ResponseSchema:
    stmt = insert(models.Device).values({
        "name": device_in.name,
        "firmware_version": device_in.firmware_version,
        "is_on": device_in.is_on,
    }).returning(models.Device.id)

    await db.execute(stmt)

    await db.commit()
    return ResponseSchema(
        status_code=status.HTTP_201_CREATED,
        detail="device created",
    )

async def get_device(
        db: AsyncSession,
        device_id: int
) -> DeviceOut | None:
    query = (
        select(models.Device)
        .options(selectinload(models.Device.batteries))
        .where(models.Device.id == device_id)
    )
    result = (await db.execute(query)).unique().scalar_one_or_none()
    return result

async def list_devices(
        db: AsyncSession,
        skip: int = 0,
        limit: int = 100,
) -> List[schemas.DeviceOut]:
    query = select(models.Device).options(selectinload(models.Device.batteries)).offset(skip).limit(limit)
    temp = await db.execute(query)
    result = temp.scalars().all()
    return result

async def update_device(
        db: AsyncSession,
        device_id: int,
        update_devise: schemas.DeviceUpdate
) -> ResponseSchema:
    device = await get_device(db, device_id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    stmt = (
        update(models.Device)
        .values({
            "name":update_devise.name,
            "firmware_version": update_devise.firmware_version,
            "is_on": update_devise.is_on,
        })
        .where(models.Device.id == device_id)
        .returning(models.Device)
    )
    await db.execute(stmt)
    await db.commit()
    return ResponseSchema(
        status_code=status.HTTP_200_OK,
        detail="device updated",
    )

async def delete_device(
        db: AsyncSession,
        device_id: int
) -> ResponseSchema:
    device = await get_device(db, device_id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    stmt = delete(models.Device).where(models.Device.id == device_id)
    await db.execute(stmt)
    await db.commit()
    return ResponseSchema(
        status_code=status.HTTP_204_NO_CONTENT,
        detail="device deleted",
    )
