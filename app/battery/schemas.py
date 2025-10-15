from pydantic import BaseModel
from typing import Optional

"""
Pydantic-схемы для валидации и сериализации данных.
--для Battery.
--используются в API для запросов и ответов.
"""

class BatteryBase(BaseModel):
    name: str
    nominal_voltage: float
    remaining_capacity: float
    service_life_months: int

class BatteryCreate(BatteryBase):
    device_id: Optional[int] = None

class BatteryUpdate(BaseModel):
    name: Optional[str]
    nominal_voltage: Optional[float]
    remaining_capacity: Optional[float]
    service_life_months: Optional[int]
    device_id: Optional[int]

class BatteryOut(BatteryBase):
    id: int
    device_id: Optional[int]
    class Config:
        orm_mode = True