from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router
from app.api.password import router as password_router
from app.seed import seed_db

app = FastAPI(
    title="Password Strength Service",
    description="Сервис проверки устойчивости паролей",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    seed_db()

app.include_router(health_router, prefix="/api", tags=["health"])
app.include_router(password_router, prefix="/api/password", tags=["password"])