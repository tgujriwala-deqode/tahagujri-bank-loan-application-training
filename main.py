
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db

from routers.applications import router as application_router
from routers.customers import router as customer_router


# Create FastAPI application
app = FastAPI(
    title="Bank Loan Application Management System",
    description="API for managing bank loan applications",
    version="1.0.0"
)


# Register application router
app.include_router(application_router)

# Register customer router
app.include_router(customer_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Bank Loan Application API"
    }


# Database connection check
@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):

    result = db.execute(text("SELECT version()"))

    database_version = result.scalar()

    return {
        "message": "Database connected successfully!",
        "database_version": database_version
    }
