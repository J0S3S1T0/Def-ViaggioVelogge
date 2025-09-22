from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
from database.database import get_db
from schemas.auth import UserCreate, UserOut, UserLogin   # 👈 usamos tu UserLogin
from models import user as user_model
from security.password import verify_password, get_password_hash
from security.oauth2 import create_access_token, get_current_user
from typing import Annotated
from schemas.password_reset import PasswordResetRequest, PasswordResetConfirm
from services.email_service import send_reset_password_email
import uuid

router = APIRouter(prefix="/api/auth", tags=["auth"])

# ✅ Registro
@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(
    user_create: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(user_model.User).filter(
        (user_model.User.email == user_create.email) |
        (user_model.User.username == user_create.username)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El email o nombre de usuario ya están registrados."
        )

    hashed_password = get_password_hash(user_create.password)

    new_user = user_model.User(
        username=user_create.username,
        email=user_create.email,
        password_hash=hashed_password,
        role_id=3,
        is_active=True
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"msg": "Usuario registrado correctamente"}

# ✅ Login con JSON (email y password)
@router.post("/login")
def login(
    login_data: UserLogin,        # 👈 tu esquema
    db: Session = Depends(get_db)
):
    user = db.query(user_model.User).filter(
        user_model.User.email == login_data.email,
        user_model.User.deleted_at.is_(None),
        user_model.User.is_active == True
    ).first()

    if not user or not verify_password(login_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas o cuenta no activada.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user.last_login = datetime.utcnow()
    db.commit()

    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(user.id), "role_id": str(user.role_id)},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role_id": user.role_id
        }
    }

# ✅ Obtener usuario actual
@router.get("/me", response_model=UserOut)
def read_users_me(current_user: Annotated[user_model.User, Depends(get_current_user)]):
    return current_user

# ✅ Forgot Password
@router.post("/forgot-password")
def forgot_password(
    request: PasswordResetRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    user = db.query(user_model.User).filter(
        user_model.User.email == request.email,
        user_model.User.deleted_at.is_(None),
        user_model.User.is_active == True
    ).first()

    if not user:
        return {"msg": "Si el email está registrado, recibirás un enlace para restablecer tu contraseña."}

    reset_token = str(uuid.uuid4())
    user.reset_token = reset_token
    user.reset_token_expires = datetime.utcnow() + timedelta(hours=1)
    db.commit()

    reset_link = f"http://localhost:5173/reset-password?token={reset_token}"

    send_reset_password_email(user.email, reset_link)

    return {"msg": "Si el email está registrado, recibirás un enlace para restablecer tu contraseña."}

# ✅ Reset Password
@router.post("/reset-password")
def reset_password(
    request: PasswordResetConfirm,
    db: Session = Depends(get_db)
):
    user = db.query(user_model.User).filter(
        user_model.User.reset_token == request.token,
        user_model.User.reset_token_expires > datetime.utcnow(),
        user_model.User.deleted_at.is_(None),
        user_model.User.is_active == True
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Token inválido o expirado."
        )

    user.password_hash = get_password_hash(request.new_password)
    user.reset_token = None
    user.reset_token_expires = None
    db.commit()

    return {"msg": "Contraseña restablecida correctamente."}
