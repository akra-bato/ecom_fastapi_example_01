from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.categories import Category
from app.schemas.categories import CategoryCreate, CategoryUpdate
from app.utils.responses import ResponseHandler


class CategoryService:
    @staticmethod
    async def get_all_categories(db: AsyncSession, page: int, limit: int, search: str = ""):
        query = (
            select(Category)
            .order_by(Category.id.asc())
            .filter(Category.name.contains(search))
            .limit(limit).offset((page - 1) * limit)
        )
        result = await db.execute(query)
        categories = result.unique().scalars().all()     
        message = f"Page {page} with {limit} categories"  
        return ResponseHandler.success(message, categories)
 
    @staticmethod
    async def get_category(db: AsyncSession, category_id: int):
        query = (
            select(Category)
            .filter(Category.id == category_id)
        )
        result = await db.execute(query)
        category = result.scalars().first()
        if not category:
            ResponseHandler.not_found_error("Category", category_id)
        return ResponseHandler.get_single_success(category.name, category_id, category)

    @staticmethod
    async def create_category(db: AsyncSession, category: CategoryCreate):
        category_dict = category.dict()
        db_category = Category(**category_dict)
        db.add(db_category)
        await db.commit()
        await db.refresh(db_category)
        return ResponseHandler.create_success(db_category.name, db_category.id, db_category)

    @staticmethod
    async def update_category(db: AsyncSession, category_id: int, updated_category: CategoryUpdate):
        query = select(Category).filter(Category.id == category_id)
        result = await db.execute(query)
        category = result.scalars().first()        
        if not category:
            ResponseHandler.not_found_error("Category", category_id)

        for key, value in updated_category.model_dump().items():
            setattr(category, key, value)

        await db.commit()
        await db.refresh(category)
        return ResponseHandler.update_success(category.name, category.id, category)

    @staticmethod
    async def delete_category(db: AsyncSession, category_id: int):
        query = (
            select(Category)
            .filter(Category.id == category_id)
        )
        result = await db.execute(query)
        category = result.scalars().first()  
        if not category:
            ResponseHandler.not_found_error("Category", category_id)
        await db.delete(category)
        await db.commit()
        return ResponseHandler.delete_success(category.name, category.id, category)