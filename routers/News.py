from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.params import Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud import Category, News

# 创建 APIRouter 实例
router = APIRouter(prefix="/api/news", tags=["News"])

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

@router.get("/list")
async def get_news_list(
        session: AsyncSession = Depends(get_db),
        page: int=1,
        page_size: int= Query(10, alias="pageSize", le=100),
        category_id: int = Query(..., alias="categoryId"),
):
    offset = (page - 1) * page_size
    news_list = await News.get_news_by_category_id(session, category_id, offset, page_size)
    total = await News.get_news_count_by_category_id(session, category_id)
    hasMore = offset + len(news_list) < total
    return {
        "code": 200,
        "msg": "获取新闻列表成功",
        "data": {
            "list": news_list,
            "total": total,
            "hasMore": hasMore
        }
    }

@router.get("/detail")
async def get_news_detail(
        session: AsyncSession = Depends(get_db),
        news_id: int = Query(..., alias="newsId")
):
    new = await News.get_news_by_news_id(session, news_id)
    if not new:
        raise HTTPException(status_code=404,detail=f"Id为{news_id}的新闻不存在")

    new.views = new.views + 1
    if await News.update_news(session, new):
        related = await News.get_related_news(session, news_id, new.category_id, 10)
        return {
            "code": 200,
            "msg": "获取新闻成功",
            "data": {
                "id": new.id,
                "title": new.title,
                "description": new.description,
                "content": new.content,
                "image": new.image,
                "author": new.author,
                "categoryId": new.category_id,
                "views": new.views,
                "publish_time": new.publish_time,
                "related_news": related
            }
        }
    else:
        raise HTTPException(status_code=404, detail="更新浏览量失败")