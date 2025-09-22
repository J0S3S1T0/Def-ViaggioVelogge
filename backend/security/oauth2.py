# backend/security/oauth2.py

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from database.database import get_db
from models.user import User
import os

# 🔹 Cargar variables de entorno
SECRET_KEY = os.getenv("SECRET_KEY", "clave_secreta")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

# 🔹 El tokenUrl debe ser el path COMPLETO del login en tu API (sin duplicar prefijos)
# Como en main.py tienes: app.include_router(auth.router, prefix="/api/auth")
# y en auth.router el endpoint es @router.post("/login")
# entonces la URL es: /api/auth/login
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login-oauth2")

def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    """
    Genera un token JWT con expiración.
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_access_token(token: str) -> dict | None:
    """
    Decodifica un token JWT y devuelve el payload.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None

def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> User:
    """
    Obtiene el usuario actual desde el token JWT.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudo validar credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = decode_access_token(token)
    if not payload:
        raise credentials_exception

    user_id = payload.get("sub")
    if user_id is None:
        raise credentials_exception

    user = db.query(User).filter(User.id == int(user_id), User.deleted_at.is_(None)).first()
    if not user:
        raise credentials_exception

    return user

def get_current_admin(user: User = Depends(get_current_user)) -> User:
    """
    Requiere que el usuario sea administrador (role_id = 1).
    """
    if user.role_id != 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado: solo administradores"
        )
    return user

def get_current_advisor(user: User = Depends(get_current_user)) -> User:
    """
    Requiere que el usuario sea asesor (role_id = 2).
    """
    if user.role_id != 2:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado: solo asesores"
        )
    return user
