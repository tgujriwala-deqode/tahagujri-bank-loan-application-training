
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


# Allowed loan application statuses
LoanStatus = Literal["Pending", "Approved", "Rejected"]


# Applicant input schema
class ApplicantCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=3, max_length=50)
    age: int = Field(ge=18, le=100)
    phone: str = Field(pattern=r"^[0-9]{10}$")
    monthly_income: float = Field(gt=0)


# Applicant response schema
class ApplicantOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int
    phone: str
    monthly_income: float


# Loan application creation schema
class LoanApplicationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    applicant_id: int = Field(gt=0)
    loan_amount: float = Field(gt=0)
    tenure_months: int = Field(ge=1, le=360)
    loan_purpose: str = Field(min_length=3, max_length=100)

# Full loan application update schema (PUT)
class LoanApplicationUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    loan_amount: float = Field(gt=0)
    tenure_months: int = Field(ge=1, le=360)
    loan_purpose: str = Field(min_length=3, max_length=100)
    status: LoanStatus


# Partial loan application update schema (PATCH)
class LoanApplicationPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    loan_amount: float | None = Field(default=None, gt=0)
    tenure_months: int | None = Field(default=None, ge=1, le=360)
    loan_purpose: str | None = Field(
        default=None,
        min_length=3,
        max_length=100
    )
    status: LoanStatus | None = None


# Loan application response schema
class LoanApplicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    application_id: int
    applicant_id: int
    loan_amount: float
    tenure_months: int
    loan_purpose: str
    status: LoanStatus
    created_at: datetime
    applicant: ApplicantOut
