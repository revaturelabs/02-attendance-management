from datetime import datetime, timedelta, timezone
from fastapi import Depends, Header
from jose import JWTError, jwt
import bcrypt
from app.config import settings
from app.exceptions import ForbiddenException
from app.database import get_db


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta or timedelta(minutes=settings.jwt_expire_minutes)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token, settings.jwt_secret, algorithms=[settings.jwt_algorithm]
        )
        return payload
    except JWTError:
        raise ForbiddenException("access this resource — invalid or expired token")


async def get_current_user(
    authorization: str = Header(...), db=Depends(get_db)
) -> dict:
    if not authorization.startswith("Bearer "):
        raise ForbiddenException("access this resource — missing Bearer token")
    token = authorization.split(" ", 1)[1]
    payload = verify_token(token)
    user_id = payload.get("sub")
    if not user_id:
        raise ForbiddenException("access this resource — invalid token payload")
    from bson import ObjectId

    user = await db.users.find_one({"_id": ObjectId(user_id)})
    if not user:
        raise ForbiddenException("access this resource — user not found")
    user["_id"] = str(user["_id"])
    return user
