from fastapi import APIRouter

# Import sub-routers
from src.routes import auth, configs, customers, transactions, health

# Version prefix
api_v1_router = APIRouter(prefix="/api/v1")

# Include modules (grouped by Swagger tags)
api_v1_router.include_router(auth.router, tags=["Authentication"])
api_v1_router.include_router(configs.router, tags=["Configurations"])
api_v1_router.include_router(customers.router, tags=["Customers"])
api_v1_router.include_router(transactions.router, tags=["Transactions"])
api_v1_router.include_router(health.router, tags=["Health"])
