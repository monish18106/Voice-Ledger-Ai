# required imports

from uuid import UUID

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.product_create import ProductCreate
from schemas.product_response import ProductResponse
from schemas.product_update import ProductUpdate
from services.product_query_service import ProductQueryService
from services.product_service import ProductService

router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.get(
    "",
    response_model=list[ProductResponse],
)
async def get_products(
    db: Session = Depends(get_db),
):

    return await ProductQueryService.get_products(db)


@router.post("")
async def create_product(
    request: ProductCreate,
    db: Session = Depends(get_db),
):

    try:

        product = await ProductService.create_product(
            db=db,
            request=request,
        )

        return {
            "success": True,
            "message": "Product created successfully.",
            "product_id": str(product.id),
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.put("/{product_id}")
async def update_product(
    product_id: UUID,
    request: ProductUpdate,
    db: Session = Depends(get_db),
):

    try:

        product = await ProductService.update_product(
            db=db,
            product_id=product_id,
            request=request,
        )

        return {
            "success": True,
            "message": "Product updated successfully.",
            "product_id": str(product.id),
        }

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


@router.delete("/{product_id}")
async def delete_product(
    product_id: UUID,
    db: Session = Depends(get_db),
):

    try:

        await ProductService.delete_product(
            db=db,
            product_id=product_id,
        )

        return {
            "success": True,
            "message": "Product deleted successfully."
        }

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )

    except Exception:

        raise HTTPException(
            status_code=400,
            detail=(
                "Cannot delete product because it is used by "
                "orders or transactions."
            ),
        )