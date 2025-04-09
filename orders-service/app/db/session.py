import os
from typing import Generator

#from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base#, sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

# Используем тот же URL, что и в alembic.ini
DATABASE_URL = os.getenv('DATABASE_URI')

engine = create_async_engine(DATABASE_URL, echo=True)
# engine = create_engine(DATABASE_URL)

Base = declarative_base()
#Base.metadata.create_all(engine)

async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
# init_models()

AsyncSessionLocal = async_sessionmaker(
    engine, class_ = AsyncSession, expire_on_commit=False
)

async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()
            
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# def get_db() -> Generator:
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

