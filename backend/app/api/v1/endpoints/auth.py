from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.database import get_db
from app.utils.auth import verify_password, create_access_token, get_current_user
from app.utils.response_utils import success_response
from app.exceptions import ForbiddenException

router = APIRouter(prefix="/auth", tags=["Auth"])


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
async def login(body: LoginRequest, db: AsyncIOMotorDatabase = Depends(get_db)):
    user = await db.users.find_one({"email": body.email})
    if not user or not verify_password(body.password, user["password"]):
        raise ForbiddenException("login — invalid email or password")
    token = create_access_token({"sub": str(user["_id"]), "role": user["role"]})
    return success_response(
        {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": str(user["_id"]),
                "name": user["name"],
                "email": user["email"],
                "role": user["role"],
            },
        },
        "Login successful",
    )


@router.get("/me")
async def me(current_user: dict = Depends(get_current_user)):
    return success_response(
        {
            "id": current_user["_id"],
            "name": current_user["name"],
            "email": current_user["email"],
            "role": current_user["role"],
        }
    )
