import hashlib
import uuid
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.User import User
from models.UserToken import UserToken
from schemas.UserRequest import UserRequest


# 根据用户名查询数据库
async def get_user_by_username(session: AsyncSession, username: str):
    result = await session.execute(select(User).where(User.username == username))
    return result.scalar_one_or_none()

# 注册用户
async def register_user(session: AsyncSession, user: UserRequest):
    pwd_digest = hashlib.sha256(user.password.encode()).hexdigest()
    user = User(username=user.username, password=pwd_digest)
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user

# 生成token
async def generate_token(session: AsyncSession, user_id: int):
    token = str(uuid.uuid4())
    expire_date = datetime.now() + timedelta(days=1)
    result = await session.execute(select(UserToken).where(UserToken.user_id == user_id))
    user_token = result.scalar_one_or_none()
    if user_token is None:
        user_token = UserToken(user_id=user_id, token=token, expires_at=expire_date)
        session.add(user_token)
        await session.commit()
        await session.refresh(user_token)
        return user_token
    else:
        if user_token.expires_at < datetime.now():
            user_token.expires_at = expire_date
            user_token.token = token
            session.add(user_token)
            await session.commit()
            await session.refresh(user_token)
            return user_token
        else:
            return user_token


# 验证token
async def verify_token(session: AsyncSession, token: str):
    result = await session.execute(select(UserToken).where(UserToken.token == token))
    user_token = result.scalar_one_or_none()
    if user_token is None:
        return False
    else:
        if user_token.expires_at < datetime.now():
            return False
        else:
            return True

