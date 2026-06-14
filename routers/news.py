from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud import Category

# 创建 APIRouter 实例
router = APIRouter(prefix="/api/news", tags=["news"])

@router.get("/categories")
async def get_categories(
        session: Annotated[AsyncSession, Depends(get_db)],
        skip: int=0,
        limit: int=100
):
    categories = await Category.get_categories(session, skip, limit)
    return {
        "code": 200,
        "msg": "获取新闻分类成功",
        "data": categories,
    }
