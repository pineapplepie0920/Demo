from sqlalchemy import select, func, update
from sqlalchemy.ext.asyncio import AsyncSession

from models.News import News


# 查询指定分类下的所有新闻数据--分页
async def get_news_by_category_id(db: AsyncSession, category_id: int, skip: int = 0, limit: int = 10):
    select_news = await db.execute(select(News).where(News.category_id == category_id).offset(skip).limit(limit))
    return select_news.scalars().all()

# 统计指定分类的新闻总数
async def get_news_count_by_category_id(db: AsyncSession, category_id: int):
    result = await db.execute(select(func.count(News.id)).where(News.category_id == category_id))
    return result.scalars().one()

# 查询某条新闻
async def get_news_by_news_id(db: AsyncSession, news_id: int):
    result = await db.execute(select(News).where(News.id == news_id))
    return result.scalar_one_or_none()

# 更新
async def update_news(db: AsyncSession, news: News):
    result = await db.execute(update(News).where(News.id == news.id).values(
        title=news.title,
        description=news.description,
        content=news.content,
        image=news.image,
        author=news.author,
        category_id=news.category_id,
        views=news.views,
        publish_time=news.publish_time,
    ))
    await db.commit()
    return result.rowcount > 0


# 查询推荐新闻
async def get_related_news(db: AsyncSession, news_id: int, category_id: int, limit: int = 5):
    result = await db.execute(select(News).where(News.id != news_id, News.category_id == category_id)
                              .offset(limit)
                              .limit(limit)
                              .order_by(News.views.desc(), News.publish_time.desc()))
    related_news = result.scalars().all()
    return [{
        "id": news.id,
        "title": news.title,
        "description": news.description,
        "content": news.content,
        "image": news.image,
        "author": news.author,
        "categoryId": news.category_id,
        "views": news.views,
        "publish_time": news.publish_time
    } for news in related_news]