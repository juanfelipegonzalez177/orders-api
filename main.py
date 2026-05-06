from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import orders_router, products_router, health_router

app = FastAPI(
    title="Orders API",
    description="API REST para gestión de pedidos — Grupo A",
    version="1.0.0",
    docs_url="/api/v1/docs",
    redoc_url="/api/v1/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción pon el dominio del frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router.router)
app.include_router(orders_router.router)
app.include_router(products_router.router)