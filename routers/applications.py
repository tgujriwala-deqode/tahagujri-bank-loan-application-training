from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
    Header,
    Cookie,
    Query
)
from fastapi.responses import Response
from sqlalchemy.orm import Session, joinedload

from database import get_db
from models import Applicant, LoanApplication
from schemas import (
    LoanApplicationCreate,
    LoanApplicationOut,
    LoanApplicationUpdate,
    LoanApplicationPatch,
    LoanStatus
)

router = APIRouter(
    prefix="/applications",
    tags=["Loan Applications"]
)


# GET all loan applications
@router.get("/", response_model=list[LoanApplicationOut])
def get_all_applications(db: Session = Depends(get_db)):
    applications = (
        db.query(LoanApplication)
        .options(joinedload(LoanApplication.applicant))
        .all()
    )

    return applications


# GET loan applications by status
@router.get("/search", response_model=list[LoanApplicationOut])
def search_applications(
    status_filter: LoanStatus = Query(..., alias="status"),
    db: Session = Depends(get_db)
):
    applications = (
        db.query(LoanApplication)
        .options(joinedload(LoanApplication.applicant))
        .filter(LoanApplication.status == status_filter)
        .all()
    )

    return applications


# GET loan application by ID
@router.get("/{application_id}", response_model=LoanApplicationOut)
def get_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    application = (
        db.query(LoanApplication)
        .options(joinedload(LoanApplication.applicant))
        .filter(LoanApplication.application_id == application_id)
        .first()
    )

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan application not found"
        )

    return application

# POST - Create a new loan application
# POST - Create a loan application for an existing customer
@router.post(
    "/",
    response_model=LoanApplicationOut,
    status_code=status.HTTP_201_CREATED
)
def create_application(
    application: LoanApplicationCreate,
    db: Session = Depends(get_db)
):
    # Step 1: Check whether the customer exists
    applicant = db.query(Applicant).filter(
        Applicant.id == application.applicant_id
    ).first()

    if applicant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    try:
        # Step 2: Create loan application
        new_application = LoanApplication(
            applicant_id=applicant.id,
            loan_amount=application.loan_amount,
            tenure_months=application.tenure_months,
            loan_purpose=application.loan_purpose,
            status="Pending"
        )

        # Step 3: Add loan application to database session
        db.add(new_application)

        # Step 4: Commit transaction
        db.commit()

        # Step 5: Refresh database-generated values
        db.refresh(new_application)

        return new_application

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create loan application"
        )

# Read request headers
@router.get("/client-info")
def get_client_info(
    user_agent: str | None = Header(default=None)
):
    return {
        "user_agent": user_agent
    }


# Set cookies
@router.get("/set-cookie")
def set_cookie(response: Response):

    response.set_cookie(
        key="user_role",
        value="customer",
        httponly=True,
        max_age=3600
    )

    return {
        "message": "Cookie set successfully"
    }


# Read cookies
@router.get("/read-cookie")
def read_cookie(
    user_role: str | None = Cookie(default=None)
):
    return {
        "user_role": user_role
    }


# Set custom response headers
@router.get("/response-info")
def response_info(response: Response):

    response.headers["X-Bank-Name"] = "ABC Bank"
    response.headers["X-API-Version"] = "1.0"

    return {
        "message": "Response headers added successfully"
    }


# PUT - Update complete loan application
@router.put("/{application_id}", response_model=LoanApplicationOut)
def update_application(
    application_id: int,
    application_data: LoanApplicationUpdate,
    db: Session = Depends(get_db)
):
    application = (
        db.query(LoanApplication)
        .options(joinedload(LoanApplication.applicant))
        .filter(LoanApplication.application_id == application_id)
        .first()
    )

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan application not found"
        )

    application.loan_amount = application_data.loan_amount
    application.tenure_months = application_data.tenure_months
    application.loan_purpose = application_data.loan_purpose
    application.status = application_data.status

    try:
        db.commit()
        db.refresh(application)
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update loan application"
        )

    return application



# PATCH - Partially update loan application
@router.patch("/{application_id}", response_model=LoanApplicationOut)
def patch_application(
    application_id: int,
    application_data: LoanApplicationPatch,
    db: Session = Depends(get_db)
):
    application = (
        db.query(LoanApplication)
        .options(joinedload(LoanApplication.applicant))
        .filter(LoanApplication.application_id == application_id)
        .first()
    )

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan application not found"
        )

    update_data = application_data.model_dump(
        exclude_unset=True
    )

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided"
        )

    if any(value is None for value in update_data.values()):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Fields cannot be null"
        )

    try:
        for field, value in update_data.items():
            setattr(application, field, value)

        db.commit()
        db.refresh(application)

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update loan application"
        )

    return application



# DELETE - Delete loan application
@router.delete(
    "/{application_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    application = (
        db.query(LoanApplication)
        .filter(
            LoanApplication.application_id == application_id
        )
        .first()
    )

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan application not found"
        )

    try:
        db.delete(application)
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete loan application"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
