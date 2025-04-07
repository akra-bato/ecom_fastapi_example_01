from sqlalchemy.orm import Session
from app.schemas.products import ProductBase, ProductUpdate, ProductOut
from app.models.models import Product, Category
from app.utils.responses import ResponseHandler

class ProductsService:
    @staticmethod
    async def get_all_products(db: Session):
        products = db.query(Product).order_by(Product.id.asc()).all()
        message = f"Page with products"
        return ResponseHandler.success(message, products)

    @staticmethod
    async def get_product(db: Session, product_id: int):
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            ResponseHandler.not_found_error("Product", product_id)
        return ResponseHandler.get_single_success(product.name, product_id, product)

    @staticmethod
    async def create_product(db: Session, product: ProductBase):
        category_exists = db.query(Category).filter(Category.id == product.category_id).first()
        if not category_exists:
            ResponseHandler.not_found_error("Category", product.category_id)
        product_dict = product.model_dump()
        db_product = Product(**product_dict)
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return ResponseHandler.create_success(db_product.name, db_product.id, db_product)

    @staticmethod
    async def update_product(db: Session, product_id: int, updated_product: ProductUpdate):
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            ResponseHandler.not_found_error("Product", product_id)
        category_exists = db.query(Category).filter(Category.id == updated_product.category_id).first()
        if not category_exists:
            ResponseHandler.not_found_error("Category", updated_product.category_id)
        for key, value in updated_product.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
        return ResponseHandler.update_success(db_product.name, db_product.id, db_product)

    @staticmethod
    async def delete_product(db: Session, product_id: int):
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            ResponseHandler.not_found_error("Product", product_id)
        db.delete(db_product)
        db.commit()
        return ResponseHandler.delete_success(db_product.name, db_product.id, db_product)