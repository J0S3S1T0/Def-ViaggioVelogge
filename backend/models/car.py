# backend/models/car.py

from sqlalchemy import Column, Integer, String, Text, Numeric, ForeignKey, DateTime, Boolean
from sqlalchemy.sql import func
from database.database import Base  # ✅ Importación relativa

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    side_image_url = Column(Text, nullable=False)
    front_image_url = Column(Text, nullable=False)
    top_view_image_url = Column(Text, nullable=False)
    engine_image_url = Column(Text, nullable=False)
    top_speed = Column(Integer, nullable=False)
    acceleration_0_100 = Column(Numeric(3, 2), nullable=False)
    horsepower = Column(Integer, nullable=False)
    torque = Column(Integer, nullable=False)
    displacement = Column(Integer, nullable=False)
    weight = Column(Integer, nullable=False)
    fuel_system = Column(String(100), nullable=False)
    height = Column(Integer, nullable=False)
    length = Column(Integer, nullable=False)
    width = Column(Integer, nullable=False)
    wheelbase = Column(Integer, nullable=False)
    capacity = Column(Integer, nullable=False)
    city_consumption = Column(Numeric(3, 2), nullable=False)
    highway_consumption = Column(Numeric(3, 2), nullable=False)
    engine_configuration = Column(String(200), nullable=False)
    transmission = Column(String(100), nullable=False)
    drive_type = Column(String(100), nullable=False)
    history = Column(Text, nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, server_default=func.now())  # ✅ Ahora sí está definido
    updated_at = Column(DateTime, onupdate=func.now(), server_default=func.now())
    is_published = Column(Boolean, default=True)
    deleted_at = Column(DateTime, nullable=True)