# backend/models/user.py

from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, VARCHAR
from sqlalchemy.sql import func
from database.database import Base  # ✅ Importación relativa (para Alembic)
import uuid

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(Text, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    google_id = Column(String(255), unique=True, nullable=True)
    avatar_url = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now(), server_default=func.now())
    last_login = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    
    # ✅ Campos para recuperación de contraseña
    reset_token = Column(VARCHAR(36), nullable=True)  # UUID como string
    reset_token_expires = Column(DateTime, nullable=True)