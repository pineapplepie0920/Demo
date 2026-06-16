import hashlib

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from config.cache_conf import get_cache, set_cache
from config.db_conf import get_db
from crud import User
from crud.User import get_user_by_username
from schemas.UserRequest import UserRequest, UserAuthResponse, UserInfoResponse
from utils.EntityUtil import build_success_response

router = APIRouter(prefix="/api/user", tags=["User"])

@router.post("/register")
async def register(
        user: UserRequest,
        session: AsyncSession = Depends(get_db)
):
    user_from_db = await User.get_user_by_username(session, user.username)
    if user_from_db:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = await User.register_user(session, user)
    token = await User.generate_token(session, new_user.id)
    return build_success_response(msg="User registered", data=UserAuthResponse(token=token.token, userInfo=UserInfoResponse.model_validate(new_user)))

@router.post("/login")
async def login(user_data: UserRequest, session: AsyncSession = Depends(get_db)):
    user_from_db = await User.get_user_by_username(session, user_data.username)
    if user_from_db:
        if user_from_db.password == hashlib.sha256(user_data.password.encode()).hexdigest():
            token = await User.generate_token(session, user_from_db.id)
            return build_success_response(
                msg="登录成功",
                data=UserAuthResponse(token=token.token, userInfo=UserInfoResponse.model_validate(user_from_db))
            )
        else:
            raise HTTPException(status_code=400, detail="Incorrect username or password")
    else:
        raise HTTPException(status_code=400, detail="User does not exist")


@router.get("/read")
async def read_user(username: str):
    data = await get_cache(username)
    return build_success_response(
        msg= "获取缓存数据成功",
        data= data
    )

@router.get("/write")
async def write_user(username: str, session: AsyncSession = Depends(get_db)):
    data = await User.get_user_by_username(session, username)
    flag = await set_cache(username, 60, UserInfoResponse.model_validate(data).model_dump())
    if flag:
        return build_success_response(
            msg="设置缓存成功",
            data=None
        )
    else:
        raise HTTPException(status_code=400, detail="write data failed")
