import pytest
import pytest_asyncio
import bcrypt
from httpx import AsyncClient, ASGITransport
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime, timezone
from app.main import app
from app.database import get_db
from app.utils.auth import create_access_token

TEST_MONGO_URI = "mongodb://localhost:27017"
TEST_DB_NAME = "attendance_management_test_db"


def hash_pw(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt(rounds=4)).decode("utf-8")


@pytest_asyncio.fixture
async def test_db():
    client = AsyncIOMotorClient(TEST_MONGO_URI)
    db = client[TEST_DB_NAME]
    yield db
    await db.users.drop()
    await db.attendances.drop()
    await db.employees.drop()
    client.close()


@pytest_asyncio.fixture
async def admin_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Admin",
        "email": f"testadmin_{now.timestamp()}@test.com",
        "password": hash_pw("Admin@123"),
        "role": "admin",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def employee_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Employee",
        "email": f"testemployee_{now.timestamp()}@test.com",
        "password": hash_pw("Employee@123"),
        "role": "employee",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def auth_headers(admin_user):
    token = create_access_token(
        {"sub": str(admin_user["_id"]), "role": admin_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def employee_auth_headers(employee_user):
    token = create_access_token(
        {"sub": str(employee_user["_id"]), "role": employee_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def client(test_db):
    async def override_get_db():
        return test_db

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def sample_attendance(test_db, admin_user):
    now = datetime.now(timezone.utc)
    attendance = {
        "attendance_number": f"ATT-TEST-{int(now.timestamp())}",
        "employee_id": str(admin_user["_id"]),
        "status": "checked_in",
        "check_in_time": now,
        "check_out_time": None,
        "duration_minutes": None,
        "notes": "Test attendance record",
        "created_by": str(admin_user["_id"]),
        "created_by_name": "Test Admin",
        "version": 1,
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.attendances.insert_one(attendance)
    attendance["_id"] = result.inserted_id
    return attendance
