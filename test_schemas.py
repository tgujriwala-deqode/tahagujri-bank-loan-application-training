from pydantic import ValidationError
from schemas import (
    ApplicantCreate,
    LoanApplicationCreate,
    LoanApplicationUpdate,
    LoanApplicationPatch
)

# Test 1: Valid loan application
application = LoanApplicationCreate(
    applicant_id=4,
    loan_amount=500000,
    tenure_months=60,
    loan_purpose="Home Purchase"
)

print("Valid CREATE schema:")
print(application.model_dump())


# Test 2: Invalid applicant age
try:
    ApplicantCreate(
        name="Rahul Sharma",
        age=15,
        phone="9876543210",
        monthly_income=50000
    )
except ValidationError as error:
    print("\nInvalid age rejected successfully!")
    print(error)

# Test 3: Invalid phone number
try:
    ApplicantCreate(
        name="Rahul Sharma",
        age=28,
        phone="12345",
        monthly_income=50000
    )
except ValidationError as error:
    print("\nInvalid phone rejected successfully!")
    print(error)

# Test 4: Invalid loan amount
try:
    LoanApplicationUpdate(
        loan_amount=-500000,
        tenure_months=60,
        loan_purpose="Home Purchase",
        status="Approved"
    )
except ValidationError as error:
    print("\nInvalid loan amount rejected successfully!")
    print(error)


# Test 5: Invalid loan status
try:
    LoanApplicationPatch(status="Completed")
except ValidationError as error:
    print("\nInvalid loan status rejected successfully!")
    print(error)


print("\nSchema validation tests completed!")