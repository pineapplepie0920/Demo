from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.Category import Category

# 查询所有数据--分页
async def get_categories(db: AsyncSession, skip: int = 0, limit: int = 100):
    result =  await db.execute(select(Category).offset(skip).limit(limit))
    return result.scalars().all()


