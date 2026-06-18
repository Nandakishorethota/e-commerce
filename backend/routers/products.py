from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.schemas import ProductCreate
from backend.database import get_db
from backend.dependencies import get_current_admin
from backend import database_models

router= APIRouter(
    prefix= "/products",
    tags= [ "products" ]

)

@router.post("/")
def create_product(
    product: ProductCreate,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    db_product= database_models.Product(
       name = product.name,
       description = product.description,
       price = product.price,
       image_url = product.image_url,
       stock = product.stock,
       is_active =True
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product

@router.get("/")
def get_product(
    db: Session = Depends(get_db)
):
    return (
    db.query(database_models.Product)
    .filter(database_models.Product.is_active == True)
    .all()
)

@router.get("/stats")
def get_product_count(
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db)
):

    product_count = db.query(
        database_models.Product
    ).filter(database_models.Product.is_active == True).count()

    return {
        "products": product_count
    }

@router.get("/{product_id}")
def get_by_id(
    product_id: int,
    db: Session = Depends(get_db)
):
    product= (
        db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    ) 
      
    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db)
):

    product = db.query(
        database_models.Product
    ).filter(
        database_models.Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product.is_active = False
    db.commit()

    return {
        "message": "product deleted"
    }

@router.put("/{product_id}")
def updated_product(
    product_id: int,
    product: ProductCreate,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    
    db_product = (
    db.query(database_models.Product)
    .filter(database_models.Product.id == product_id)
    .first()
)
    if not db_product:
        raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
    db_product.name = product.name
    db_product.price = product.price
    db_product.stock = product.stock
    db_product.description = product.description
    db_product.image_url = product.image_url

    db.commit()
    db.refresh(db_product)
    return db_product

    