from fastapi import FastAPI
from app.routers import paciente_router, auth_router

app = FastAPI(
    title="SGHSS API",
    description="Sistema de Gestão Hospitalar e de Serviços de Saúde",
    version="1.0.0"
)

app.include_router(auth_router.router)
app.include_router(paciente_router.router)
