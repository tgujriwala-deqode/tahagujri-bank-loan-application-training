
from pydantic import BaseModel, Field, ConfigDict



class ApplicantDetails(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(ge=18, le=100)
    phone: str = Field(pattern=r"^[0-9]{10}$")
    monthly_income: float = Field(gt=0)


class LoanApplicationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    
    applicant: ApplicantDetails
    loan_amount: float = Field(gt=0)
    tenure_months: int = Field(ge=1, le=360)
    loan_purpose: str = Field(min_length=3, max_length=100)


class LoanApplicationResponse(BaseModel):
    application_id: int
    applicant_name: str
    loan_amount: float
    tenure_months: int
    status: str
