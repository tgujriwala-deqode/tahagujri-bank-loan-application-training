
from database import SessionLocal
from models import Applicant, LoanApplication


db = SessionLocal()

try:
    # Begin a transaction
    # All test records will be rolled back.

    # 1. Create an applicant
    applicant = Applicant(
        name="Test Applicant",
        age=28,
        phone="9876543210",
        monthly_income=50000
    )

    db.add(applicant)
    db.flush()

    print("Applicant created successfully!")
    print("Applicant ID:", applicant.id)

    # 2. Create a loan application
    loan = LoanApplication(
        applicant_id=applicant.id,
        loan_amount=250000,
        tenure_months=36,
        loan_purpose="Home renovation",
        status="Pending"
    )

    db.add(loan)
    db.flush()

    print("\nLoan application created successfully!")
    print("Application ID:", loan.application_id)

    # 3. Retrieve the applicant
    saved_applicant = db.query(Applicant).filter(
        Applicant.id == applicant.id
    ).first()

    print("\nRetrieved Applicant:")
    print("Name:", saved_applicant.name)
    print("Monthly Income:", saved_applicant.monthly_income)

    # 4. Retrieve the loan
    saved_loan = db.query(LoanApplication).filter(
        LoanApplication.application_id == loan.application_id
    ).first()

    print("\nRetrieved Loan:")
    print("Loan Amount:", saved_loan.loan_amount)
    print("Status:", saved_loan.status)

    # Roll back test records
    db.rollback()
    print("\nTest transaction rolled back successfully!")

except Exception as error:
    db.rollback()
    print("Error:", error)

finally:
    db.close()
