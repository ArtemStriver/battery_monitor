from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from app.database import Base

"""
Модели базы данных, определяющие таблицы и связи.
Основные классы:
--Device — модель устройства:
    id, name, firmware_version, is_active
    Связь: batteries (один-ко-многим)
--Battery — модель аккумулятора:
    id, name, voltage, capacity, lifetime, device_id
    Внешний ключ device_id на Device.id
    Связь: Device - Battery — один ко многим (до 5 батарей на устройство).
"""

class Device(Base):
    __tablename__ = "devices"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    firmware_version = Column(String(50), nullable=False)
    is_on = Column(Boolean, nullable=False, default=False)

    batteries = relationship("Battery", back_populates="device", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Device id={self.id} name={self.name} on={self.is_on}>"

class Battery(Base):
    __tablename__ = "batteries"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    nominal_voltage = Column(Float, nullable=False)
    remaining_capacity = Column(Float, nullable=False)
    service_life_months = Column(Integer, nullable=False)

    device_id = Column(Integer, ForeignKey("devices.id", ondelete="SET NULL"), nullable=True)
    device = relationship("Device", back_populates="batteries")

    __table_args__ = (
        CheckConstraint("nominal_voltage > 0", name="chk_voltage_positive"),
        CheckConstraint("remaining_capacity >= 0", name="chk_capacity_nonneg"),
    )

    def __repr__(self):
        return f"<Battery id={self.id} name={self.name} device_id={self.device_id}>"
