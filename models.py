
from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    Float,
    ForeignKey,
    DateTime,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


# Applicant database model
class Applicant(Base):

    __tablename__ = "applicants"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    age: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    phone: Mapped[str] = mapped_column(
        String(10),
        nullable=False
    )

    monthly_income: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    # One applicant can have multiple loan applications
    loan_applications: Mapped[list["LoanApplication"]] = relationship(
        back_populates="applicant"
    )


# Loan Application database model
class LoanApplication(Base):

    __tablename__ = "loan_applications"

    application_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    applicant_id: Mapped[int] = mapped_column(
        ForeignKey("applicants.id"),
        nullable=False
    )

    loan_amount: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    tenure_months: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    loan_purpose: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="Pending",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    # Each loan application belongs to one applicant
    applicant: Mapped["Applicant"] = relationship(
        back_populates="loan_applications"
    )
