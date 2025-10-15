from pydantic import BaseModel
from typing import Optional, List

from app.battery.schemas import BatteryOut

"""
Pydantic-схемы для валидации и сериализации данных.
--для Device.
--используются в API для запросов и ответов.
"""

class DeviceBase(BaseModel):
    name: str
    firmware_version: str
    is_on: bool

class DeviceCreate(DeviceBase):
    pass

class DeviceUpdate(BaseModel):
    name: Optional[str]
    firmware_version: Optional[str]
    is_on: Optional[bool]

class DeviceOut(DeviceBase):
    id: int
    batteries: List[BatteryOut] | None
    class Config:
        orm_mode = True

class ResponseSchema(BaseModel):
    status_code: int
    detail: str