from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class UserRequest(BaseModel):
    username: str
    password: str

class UserInfoBase(BaseModel):
    nickname: Optional[str] = Field(None, max_length=50, description="User's nickname")
    avatar: Optional[str] = Field(None, description="User's avatar url")
    gender: Optional[str] = Field(None, description="User's gender")
    bio: Optional[str] = Field(None, description="User's bio")

class UserInfoResponse(UserInfoBase):
    id: int
    username: str

    model_config = ConfigDict(
        from_attributes=True
    )

class UserAuthResponse(BaseModel):
    token: str
    user_info: UserInfoResponse = Field(..., alias="userInfo")

    model_config = ConfigDict(
        populate_by_name=True, # alias / 字段名兼容
        from_attributes=True # 允许从 ORM 对象属性中取值
    )
