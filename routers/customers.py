from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import get_db
from models import Applicant, LoanApplication
from schemas import ApplicantCreate, ApplicantOut
router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.post("/", response_model=ApplicantOut, status_code=status.HTTP_201_CREATED)
def create_customer(
    customer: ApplicantCreate,
    db: Session = Depends(get_db)
):
    new_customer = Applicant(
        name=customer.name,
        age=customer.age,
        phone=customer.phone,
        monthly_income=customer.monthly_income
    )

    try:
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)

        return new_customer

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to create customer"
        )


@router.get("/")
def get_customers(db: Session = Depends(get_db)):

    customers = (
        db.query(
            Applicant.id,
            Applicant.name,
            func.count(LoanApplication.application_id).label(
                "total_applications"
            )
        )
        .outerjoin(
            LoanApplication,
            Applicant.id == LoanApplication.applicant_id
        )
        .group_by(Applicant.id, Applicant.name)
        .all()
    )

    customer_list = [
        {
            "customer_id": customer.id,
            "customer_name": customer.name,
            "total_applications": customer.total_applications
        }
        for customer in customers
    ]

    return {
        "total_customers": len(customer_list),
        "customers": customer_list
    }

@router.get("/{customer_id}", response_model=ApplicantOut)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    customer = db.query(Applicant).filter(
        Applicant.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer