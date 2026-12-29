#JWT 用户登录身份认证
#用户登录成功后，系统给用户发一张有有效期的电子通行证（Token）。
# 以后用户访问接口时，出示这张通行证，就能证明自己的身份。

from datetime import datetime, timedelta, timezone

from jwt import algorithms

import jwt
from app.core.config import settings

ALGORITHM = "HS256"

def create_access_token(user_id: int):
    now = datetime.now(timezone.utc)

    payload ={
        "sub":str(user_id),
        "type":"access",
        "iat":now,
        "exp": now + timedelta(minutes=settings.jwt_expire_minutes)
    }

    return jwt.encode(
        payload,
        settings.jwt_secret,
        algorithm=ALGORITHM
    )

def decode_access_token(token:str):
    payload = jwt.decode(
        token,
        settings.jwt_secret,
        algorithms=[ALGORITHM],

        options = {"require":["sub","exp"]}
    )

    if payload.get("type")!="access":
        raise jwt.InvalidTokenError("Invalid token type")

    return int(payload["sub"])