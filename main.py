
from fastapi import FastAPI, HTTPException

# Create FastAPI application
app= FastAPI(
    title="Bank Loan Application API",
    description="API for managing bank loan applications",
    version="1.0.0"
)

# Hardcoded sample records
loan_applications = [
    {
        "application_id": 101,
        "applicant_name": "Rahul Sharma",
        "loan_amount": 500000.0,
        "status": "pending"
    },
    {
        "application_id": 102,
        "applicant_name": "Priya Verma",
        "loan_amount": 800000.0,
        "status": "approved"
    },
    {
        "application_id": 103,
        "applicant_name": "Amit Patel",
        "loan_amount": 300000.0,
        "status": "rejected"
    }
]

@app.get("/")
def home():
    return {
        "message": "Welcome to Bank Loan Application API"
    }


# Get all loan applications
@app.get("/applications")
def get_all_applications():
    return {
        "total": len(loan_applications),
        "applications": loan_applications
    }


# Get application by ID (Path Parameter)
@app.get("/applications/{application_id}")
def get_application(application_id: int):

    for application in loan_applications:

        if application["application_id"] == application_id:
            return application

    raise HTTPException(
        status_code=404,
        detail="Loan application not found"
    )


# Search applications by status (Query Parameter)
@app.get("/search")
def search_applications(status: str = "pending"):

    results = [
        application
        for application in loan_applications
        if application["status"].lower() == status.lower()
    ]

    return {
        "status": status,
        "total": len(results),
        "applications": results
    }
