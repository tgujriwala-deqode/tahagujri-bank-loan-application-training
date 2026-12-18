from fastapi import APIRouter

from storage import loan_applications


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

@router.get("/")
def get_customers():

    customers = {}

    for application in loan_applications:

        name = application["applicant_name"]

        if name not in customers:
            customers[name] = {
                "customer_name": name,
                "total_applications": 0
            }

        customers[name]["total_applications"] += 1

    return {
        "total_customers": len(customers),
        "customers": list(customers.values())
    }