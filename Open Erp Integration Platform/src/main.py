from fastapi import FastAPI
from src.routes.api_v1 import api_v1_router
from src.logger import setup_logging

# Configure logging
logger = setup_logging()

# FastAPI app
app = FastAPI(
    title="Open ERP Integration Platform",
    description="Middleware to integrate Odoo & ERPNext with real-time Kafka + Prefect pipelines",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Register versioned API
app.include_router(api_v1_router)

@app.on_event("startup")
async def startup_event():
    logger.info("🚀 ERP Integration Platform started!")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("🛑 ERP Integration Platform shutting down.")
