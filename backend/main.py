import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.security import OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi

# importa tus routers
from routers import auth, users, cars, accessories, consultations, user_car_gallery
from database.database import Base, engine
from models import role, user, car, accessory, consultation, cart_item

# ✅ PRIMERO: Crea la app
app = FastAPI(title="Portfolio de Autos - ADSO", version="1.0.0")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# ✅ LUEGO: Configura OpenAPI para que el tokenUrl quede bien
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        routes=app.routes,
    )
    if (
        "components" in openapi_schema
        and "securitySchemes" in openapi_schema["components"]
        and "OAuth2PasswordBearer" in openapi_schema["components"]["securitySchemes"]
    ):
        openapi_schema["components"]["securitySchemes"]["OAuth2PasswordBearer"]["flows"]["password"]["tokenUrl"] = "/api/auth/login"
    app.openapi_schema = openapi_schema
    return openapi_schema

app.openapi = custom_openapi

# ✅ LUEGO: Configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ LUEGO: Incluye los routers
# 🔹 El prefijo solo lo ponemos aquí, no dentro de cada router
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(cars.router, prefix="/api/cars", tags=["cars"])
app.include_router(accessories.router, prefix="/api/accessories", tags=["accessories"])
app.include_router(consultations.router, prefix="/api/consultations", tags=["consultations"])
app.include_router(user_car_gallery.router, prefix="/api/user-car-gallery", tags=["user_car_gallery"])

@app.get("/")
def read_root():
    return {"message": "Bienvenido al Backend del Portfolio de Autos - ADSO"}
