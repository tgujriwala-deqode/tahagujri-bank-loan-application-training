from fastapi import (
    APIRouter,
    HTTPException,
    status,
    Header,
    Cookie,
    Query
)
from fastapi.responses import Response

from schemas import (
    LoanApplicationCreate,
    LoanApplicationResponse,
    LoanApplicationUpdate,
    LoanApplicationPatch
)

from storage import loan_applications


router = APIRouter(
    prefix="/applications",
    tags=["Loan Applications"]
)


# GET - Retrieve all applications
@router.get("/", response_model=list[LoanApplicationResponse])
def get_all_applications():
    return loan_applications

@router.get("/search")
def search_applications(status_filter: str = Query(default="pending", alias="status")):

    results = [
        application
        for application in loan_applications
        if application["status"].lower() == status_filter.lower()
    ]

    return {
        "status": status_filter,
        "total": len(results),
        "applications": results
    }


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


# GET - Retrieve application by ID
@router.get(
    "/{application_id}",
    response_model=LoanApplicationResponse
)
def get_application(application_id: int):

    for application in loan_applications:
        if application["application_id"] == application_id:
            return application

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Loan application with ID {application_id} not found"
    )




# POST - Create a new application
@router.post(
    "/",
    response_model=LoanApplicationResponse,
    status_code=status.HTTP_201_CREATED
)
def create_application(application: LoanApplicationCreate):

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


# PUT - Completely replace an application
@router.put(
    "/{application_id}",
    response_model=LoanApplicationResponse
)
def update_application(
    application_id: int,
    updated_data: LoanApplicationUpdate
):

    for index, application in enumerate(loan_applications):

        if application["application_id"] == application_id:

            updated_application = {
                "application_id": application_id,
                **updated_data.model_dump(),
                "internal_notes": application.get("internal_notes")
            }

            loan_applications[index] = updated_application

            return updated_application

    raise HTTPException(
        status_code=404,
        detail=f"Loan application with ID {application_id} not found"
    )


# PATCH - Partially update an application
@router.patch(
    "/{application_id}",
    response_model=LoanApplicationResponse
)
def patch_application(
    application_id: int,
    updated_data: LoanApplicationPatch
):

    for application in loan_applications:

        if application["application_id"] == application_id:

            updates = updated_data.model_dump(
                exclude_unset=True,
                exclude_none=True
            )

            if not updates:
                raise HTTPException(
                    status_code=400,
                    detail="Please provide at least one field to update"
                )

            application.update(updates)

            return application

    raise HTTPException(
        status_code=404,
        detail=f"Loan application with ID {application_id} not found"
    )


# DELETE - Delete an application
@router.delete(
    "/{application_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_application(application_id: int):

    for index, application in enumerate(loan_applications):

        if application["application_id"] == application_id:

            loan_applications.pop(index)

            return Response(status_code=status.HTTP_204_NO_CONTENT)

    raise HTTPException(
        status_code=404,
        detail=f"Loan application with ID {application_id} not found"
    )

