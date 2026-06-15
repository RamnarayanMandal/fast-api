from repositories.product_repository import ProductRepository
from models.product import Product
from schema.product_schema import ProductResponse


class ProductService:

    @staticmethod
    def get_all_products(db, skip=0, limit=10, search=None):

        result = ProductRepository.get_all(db, skip, limit, search)

        return {
            "items": [
               ProductResponse.model_validate(p).model_dump()
               for p in result["items"]
            ],
            "total": result["total"],
            "skip": result["skip"],
            "limit": result["limit"]
        }

    @staticmethod
    def get_product_by_id(db, product_id):

        product = ProductRepository.get_by_id(db, product_id)

        if not product:
            return None

        return ProductResponse.model_validate(product)

    @staticmethod
    def add_product(db, product_data):

        product = Product(
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            quantity=product_data.quantity
        )

        created = ProductRepository.add(db, product)

        return ProductResponse.model_validate(created)

    @staticmethod
    def update_product(db, product_id, product_data):

        updated = Product(
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            quantity=product_data.quantity
        )

        product = ProductRepository.update(db, product_id, updated)

        if not product:
            return None

        return ProductResponse.model_validate(product)

    @staticmethod
    def remove_product(db, product_id):

        product = ProductRepository.delete(db, product_id)

        if not product:
            return None

        return ProductResponse.model_validate(product)