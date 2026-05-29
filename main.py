from contextlib import asynccontextmanager
from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text

from app.shared.infrastructure.persistence.mysql.database.database import Database, create_tables

import logging

# The database global instance
db_instance = Database()

@asynccontextmanager
async def lifespan(_app: FastAPI):
    """
    Async method to manage the lifespan of the application.

    Args:
        _app: The FastAPI application.
    """
    logging.info("Starting the application...")

    db_instance.connect()
    logging.info("Database connection established...")

    # Create all tables if they don't exist
    await create_tables()
    logging.info("Database tables created successfully...")

    # Seed the CSV files into the database
    async with db_instance.SessionLocal() as session:

        try:


            logging.info("Vehicle seeding completed successfully.")
        except Exception as e:
            logging.error(f"Seeding failed with error: {str(e)}")
            logging.info("The application will continue without seeding.")

    try:
        yield
    finally:
        logging.info("Closing the application...")
        if db_instance.engine:
            await db_instance.shutdown()
        logging.info("Database connection closed.")

    logging.info("Closing the application...")

# Creates the FastAPI application
app = FastAPI(
    title="Intiva Web Services",
    description="API to simulate vehicle loans in Peru and calculate payment amounts.",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],        # GET, POST, PUT, DELETE, PATCH
    allow_headers=["*"],        # Authorization, Content-Type, Accept
)

@app.get("api/v1/health")
async def health_check():
    """
    Check if the database and tables are ready
    """
    try:
        async with db_instance.SessionLocal() as session:
            await session.execute(text("SELECT 1"))

        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": "healthy", "database": "connected"}
        )

    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "unhealthy", "error": str(e)}
        )
