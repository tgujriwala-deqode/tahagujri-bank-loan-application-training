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


class LoanApplicationUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    applicant_name: str = Field(min_length=3, max_length=50)
    loan_amount: float = Field(gt=0)
    tenure_months: int = Field(ge=1, le=360)
    status: str = Field(min_length=3)


class LoanApplicationPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    applicant_name: str | None = Field(default=None, min_length=3, max_length=50)
    loan_amount: float | None = Field(default=None, gt=0)
    tenure_months: int | None = Field(default=None, ge=1, le=360)
    status: str | None = Field(default=None, min_length=3)