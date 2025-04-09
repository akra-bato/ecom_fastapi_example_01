from sqlalchemy import select, inspect
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from app.schemas.products import ProductBase, ProductUpdate, ProductOut
from app.models.models import Product, Category
from app.utils.responses import ResponseHandler

class ProductsService:
    @staticmethod
    async def get_all_products(db: AsyncSession):
        query = (
            select(Product)
            .options(joinedload(Product.category))
            .order_by(Product.id.asc())
        )
        result = await db.execute(query)
        products = result.scalars().all()      
        message = f"Page with products"
        return ResponseHandler.success(message, products)

    @staticmethod
    async def get_product(db: AsyncSession, product_id: int):
        print("Product class:", Product)
        print("Product mapper:", inspect(Product))        
        query = select(Product).filter(Product.id == product_id)
        result = await db.execute(query)
        product = result.scalars().first()
        if not product:
            ResponseHandler.not_found_error("Product", product_id)
        return ResponseHandler.get_single_success(product.name, product_id, product)

    @staticmethod
    async def create_product(db: AsyncSession, product: ProductBase):
        query = (
            select(Category)
            .options(joinedload(Product.category))
            .filter(Category.id == product.category_id)
        )
        result = await db.execute(query)
        category = result.scalars().first()
        if not category:
            ResponseHandler.not_found_error("Category", product.category_id)
        product_dict = product.model_dump()
        product = Product(**product_dict)
        print("Product: ", product)
        db.add(product)
        await db.commit()
        await db.refresh(product)
        return ResponseHandler.create_success(product.name, product.id, product)

    @staticmethod
    async def update_product(db: AsyncSession, product_id: int, updated_product: ProductUpdate):
        query = select(Product).filter(Product.id == product_id)
        result = await db.execute(query)
        product = result.scalars().first()
        if not product:
            ResponseHandler.not_found_error("Product", product_id)
        query = select(Category).filter(Category.id == updated_product.category_id)
        result = await db.execute(query)
        category = result.scalars().first()
        if not category:
            ResponseHandler.not_found_error("Category", updated_product.category_id)
        for key, value in updated_product.model_dump().items():
            setattr(product, key, value)
        await db.commit()
        await db.refresh(product)
        return ResponseHandler.update_success(product.name, product.id, product)

    @staticmethod
    async def delete_product(db: AsyncSession, product_id: int):
        query = select(Product).filter(Product.id == product_id)
        result = await db.execute(query)
        product = result.scalars().first()
        if not product:
            ResponseHandler.not_found_error("Product", product_id)
        db.delete(product)
        await db.commit()
        return ResponseHandler.delete_success(product.name, product.id, product)