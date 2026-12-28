# required imports

from uuid import UUID

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from database.session import get_db

from schemas.customer_create import CustomerCreate
from schemas.customer_update import CustomerUpdate
from schemas.customer_response import CustomerResponse

from services.customer_query_service import CustomerQueryService
from services.customer_service import CustomerService

router = APIRouter(
    prefix="/customers",
    tags=["Customers"],
)


@router.get(
    "",
    response_model=list[CustomerResponse],
)
async def get_customers(
    db: Session = Depends(get_db),
):

    return await CustomerQueryService.get_customers(db)


@router.post("")
async def create_customer(

    request: CustomerCreate,

    db: Session = Depends(get_db),

):

    try:

        customer = await CustomerService.create_customer_manual(

            db=db,

            request=request,

        )

        return {

            "success": True,

            "message": "Customer created successfully.",

            "customer_id": str(customer.id),

        }

    except ValueError as e:

        raise HTTPException(

            status_code=400,

            detail=str(e),

        )


@router.put("/{customer_id}")
async def update_customer(

    customer_id: UUID,

    request: CustomerUpdate,

    db: Session = Depends(get_db),

):

    try:

        customer = await CustomerService.update_customer(

            db=db,

            customer_id=customer_id,

            request=request,

        )

        return {

            "success": True,

            "message": "Customer updated successfully.",

            "customer_id": str(customer.id),

        }

    except ValueError as e:

        raise HTTPException(

            status_code=404,

            detail=str(e),

        )