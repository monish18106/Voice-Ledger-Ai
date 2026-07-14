from fastapi import FastAPI
from sqlalchemy import text
from routes.telephony import router as telephony_router
from config import settings
from config.logging import logger
from database.database import engine
from database.__init__ import init_database
from routes.whatsapp import router as whatsapp_router
from routes.webhooks.webhooks import router as webhook_router
from routes.owner import router as owner_router
from routes.dashboard import router as dashboard_router
from routes.orders import router as orders_router
from routes.customers import router as customers_router
from routes.products import router as products_router
from routes.inventory import router as inventory_router
from routes.transactions import router as transactions_router
from routes.audit import router as audit_router
from routes.process_audio import router as process_audio_router
from fastapi.middleware.cors import CORSMiddleware
from routes.suppliers import router as supplier_router
from routes.communication import (
    router as communication_router,
)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(process_audio_router)
app.include_router(audit_router)
app.include_router(transactions_router)
app.include_router(inventory_router)
app.include_router(products_router)
app.include_router(customers_router)
app.include_router(orders_router)
app.include_router(webhook_router)
app.include_router(telephony_router)
app.include_router(whatsapp_router)
app.include_router(owner_router)
app.include_router(dashboard_router)
app.include_router(supplier_router)
app.include_router(
    communication_router
)

@app.on_event("startup")
async def startup():
    try:
        # Check database connection
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        logger.success("Successfully connected to PostgreSQL.")

        # Create tables (local development only)
        init_database()

        logger.success("Database tables initialized successfully.")

    except Exception as e:
        logger.exception(f"Database connection failed: {e}")


@app.get("/")
async def root():
    return {
        "message": "Welcome to VoiceLedger AI",
        "version": settings.app_version,
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}