from sqlalchemy import select, inspect
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.categories import Category
from app.models.products import Product
from app.schemas.products import ProductBase, ProductUpdate, ProductOut
from app.utils.responses import ResponseHandler

class ProductsService:
    @staticmethod
    async def get_all_products(db: AsyncSession, page: int, limit: int, search: str = ""):
        query = (
            select(Product)
            .order_by(Product.id.asc())
            .filter(Product.name.contains(search))
            .limit(limit).offset((page - 1) * limit)
        )
        result = await db.execute(query)
        products = result.unique().scalars().all()   
        message = f"Page {page} with {limit} products"
        return ResponseHandler.success(message, products)

    @staticmethod
    async def get_product(db: AsyncSession, product_id: int):     
        query = (
            select(Product)
            .filter(Product.id == product_id)
        )
        result = await db.execute(query)
        product = result.scalars().first()
        if not product:
            ResponseHandler.not_found_error("Product", product_id)
        return ResponseHandler.get_single_success(product.name, product_id, product)

    @staticmethod
    async def create_product(db: AsyncSession, product: ProductBase):
        query = (
            select(Category)
            .filter(Category.id == product.category_id)
        )
        result = await db.execute(query)
        category = result.scalars().first()
        if not category:
            ResponseHandler.not_found_error("Category", product.category_id)
        product_dict = product.model_dump()
        product = Product(**product_dict)
        db.add(product)
        await db.commit()
        await db.refresh(product)
        return ResponseHandler.create_success(product.name, product.id, product)

    @staticmethod
    async def update_product(db: AsyncSession, product_id: int, updated_product: ProductUpdate):
        query = (
            select(Product)
            .filter(Product.id == product_id)
        )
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
        query = (
            select(Product)
            .filter(Product.id == product_id)
        )
        result = await db.execute(query)
        product = result.scalars().first()
        if not product:
            ResponseHandler.not_found_error("Product", product_id)
        await db.delete(product)
        await db.commit()
        return ResponseHandler.delete_success(product.name, product.id, product)