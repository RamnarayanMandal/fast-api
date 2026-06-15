from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database.dependencies import get_db
from services.product_service import ProductService
from schema.product_schema import ProductCreate
from utils.response import success, error

router = APIRouter(prefix="/products", tags=["Products"])


# ✅ GET ALL (Pagination + Search + Filter)
@router.get("/")
def get_all_products(
    skip: int = 0,
    limit: int = 10,
    search: str = None,
    db: Session = Depends(get_db)
):
    result = ProductService.get_all_products(db, skip, limit, search)

    return success(
        message="Products fetched successfully",
        data=result["items"],
        meta={
            "total": result["total"],
            "skip": result["skip"],
            "limit": result["limit"]
        }
    )

# ✅ GET BY ID
@router.get("/{product_id}")
def get_product(product_id: str, db: Session = Depends(get_db)):

    product = ProductService.get_product_by_id(db, product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return success(data=product)


# ✅ CREATE
@router.post("/")
def add_product(product: ProductCreate, db: Session = Depends(get_db)):

    result = ProductService.add_product(db, product)

    return success(message="Product created", data=result)


# ✅ UPDATE
@router.put("/{product_id}")
def update_product(product_id: str, product: ProductCreate, db: Session = Depends(get_db)):

    result = ProductService.update_product(db, product_id, product)

    if not result:
        raise HTTPException(status_code=404, detail="Product not found")

    return success(message="Product updated", data=result)


# ✅ DELETE (FIXED BUG)
@router.delete("/{product_id}")
def remove_product(
    product_id: str,
    db: Session = Depends(get_db)
):
    result = ProductService.remove_product(db, product_id)

    if not result:
        raise HTTPException(status_code=404, detail="Product not found")

    return success(
        message="Product deleted successfully",
        data=result
    )