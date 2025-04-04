import os

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

from databases import Database

DATABASE_URL = os.getenv('DATABASE_URI')

#engine = create_async_engine(DATABASE_URL, echo=True)
engine = create_engine(DATABASE_URL)

Base = declarative_base()
Base.metadata.create_all(engine)

database = Database(DATABASE_URL)
# AsyncSessionLocal = sessionmaker(
#     engine, class_=AsyncSession, expire_on_commit=False
# )

# async def get_db():
#     async with AsyncSessionLocal() as session:
#         try:
#             yield session
#             await session.commit()
#         except Exception:
#             await session.rollback()
#             raise
#         finally:
#             await session.close()