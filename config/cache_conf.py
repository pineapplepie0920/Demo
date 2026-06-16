import json
from typing import Any

import redis.asyncio as redis

REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0
REDIS_PASSWORD = "123456"

redis_client = redis.Redis(
    host= REDIS_HOST,
    port= REDIS_PORT,
    db= REDIS_DB,
    password= REDIS_PASSWORD,
    decode_responses=True
)

async def get_cache(key: str):
    try:
        return await redis_client.get(key)
    except Exception as e:
        print(f"获取缓存失败:{e}")
        return None
async def get_json_cache(key: str):
    try:
        data = await redis_client.get(key)
        if data:
            return json.loads(data)
    except Exception as e:
        print(f"获取缓存失败:{e}")
        return None

async def set_cache(key: str, time: int, value: Any) -> bool:
    try:
        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False)
        await redis_client.setex(key, time, value)
        return True
    except Exception as e:
        print(f"设置缓存失败:{e}")
        return False
