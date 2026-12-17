
from fastapi import FastAPI, HTTPException

from schemas import (
    LoanApplicationCreate,
    LoanApplicationResponse
)


# Create FastAPI application
app = FastAPI(
    title="Bank Loan Application Management System",
    description="API for managing bank loan applications",
    version="1.0.0"
)


# Existing sample records Hardcoded
loan_applications = [
    {
        "application_id": 101,
        "applicant_name": "Rahul Sharma",
        "loan_amount": 500000.0,
        "tenure_months": 60,
        "status": "Pending"
    },
    {
        "application_id": 102,
        "applicant_name": "Priya Verma",
        "loan_amount": 800000.0,
        "tenure_months": 120,
        "status": "Approved"
    },
    {
        "application_id": 103,
        "applicant_name": "Amit Patel",
        "loan_amount": 300000.0,
        "tenure_months": 36,
        "status": "Rejected"
    }
]


@app.get("/")
def home():
    return {
        "message": "Welcome to Bank Loan Application API"
    }


# Get all loan applications
@app.get(
    "/applications",
    response_model=list[LoanApplicationResponse]
)
def get_all_applications():
    return loan_applications


# Get application by ID
@app.get(
    "/applications/{application_id}",
    response_model=LoanApplicationResponse
)
def get_application(application_id: int):

    for application in loan_applications:

        if application["application_id"] == application_id:
            return application

    raise HTTPException(
        status_code=404,
        detail="Loan application not found"
    )


# Search applications by status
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


# Create new loan application
@app.post(
    "/applications",
    response_model=LoanApplicationResponse,
    status_code=201
)
def create_application(application: LoanApplicationCreate):

    # Generate next application ID
    application_id = max(
        (item["application_id"] for item in loan_applications),
        default=100
    ) + 1

    new_application = {
        "application_id": application_id,
        "applicant_name": application.applicant.name,
        "loan_amount": application.loan_amount,
        "tenure_months": application.tenure_months,
        "status": "Pending",
        "internal_notes": "Application received successfully"
    }

    loan_applications.append(new_application)

    return new_application
