from sqlalchemy.orm import Session
from sqlalchemy import or_
from models.product import Product


class ProductRepository:

    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 10, search: str = None):

        query = db.query(Product)

        if search:
            query = query.filter(Product.name.ilike(f"%{search}%"))

        total = query.count()

        data = query.offset(skip).limit(limit).all()

        return {
            "items": data,
            "total": total,
            "skip": skip,
            "limit": limit
        }

    @staticmethod
    def get_by_id(db: Session, product_id: str):
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def add(db: Session, product: Product):
        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def update(db: Session, product_id: str, updated_product: Product):

        product = db.query(Product).filter(Product.id == product_id).first()

        if not product:
            return None

        product.name = updated_product.name
        product.description = updated_product.description
        product.price = updated_product.price
        product.quantity = updated_product.quantity

        db.commit()
        db.refresh(product)

        return product

    @staticmethod
    def delete(db: Session, product_id: str):

        product = db.query(Product).filter(Product.id == product_id).first()

        if not product:
            return None

        db.delete(product)
        db.commit()

        return product