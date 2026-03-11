import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone, timedelta

MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "attendance_management_db"

USERS = [
    {
        "name": "Admin User",
        "email": "admin@test.com",
        "password": "Admin@123",
        "role": "admin",
    },
    {
        "name": "HR Manager",
        "email": "hr@test.com",
        "password": "Manager@123",
        "role": "hr_manager",
    },
    {
        "name": "John Worker",
        "email": "employee@test.com",
        "password": "Employee@123",
        "role": "employee",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[MONGO_DB_NAME]

    # Seed users
    user_ids = {}
    for user_data in USERS:
        existing = await db.users.find_one({"email": user_data["email"]})
        if existing:
            print(f"  User '{user_data['email']}' already exists, skipping.")
            user_ids[user_data["role"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {
            "name": user_data["name"],
            "email": user_data["email"],
            "password": bcrypt.hashpw(user_data["password"].encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
            "role": user_data["role"],
            "created_at": now,
            "updated_at": now,
        }
        result = await db.users.insert_one(doc)
        user_ids[user_data["role"]] = str(result.inserted_id)
        print(f"  Created user: {user_data['email']} / {user_data['password']}")

    # Seed employees
    employees = [
        {
            "employee_code": "EMP-001",
            "name": "John Worker",
            "department": "Manufacturing",
            "user_id": user_ids.get("employee", ""),
        },
        {
            "employee_code": "EMP-002",
            "name": "Jane Smith",
            "department": "Assembly",
            "user_id": "",
        },
        {
            "employee_code": "EMP-003",
            "name": "Bob Martinez",
            "department": "Quality Control",
            "user_id": "",
        },
    ]

    for emp in employees:
        existing = await db.employees.find_one({"employee_code": emp["employee_code"]})
        if existing:
            print(f"  Employee '{emp['employee_code']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        emp["created_at"] = now
        emp["updated_at"] = now
        emp["created_by"] = user_ids.get("admin", "")
        await db.employees.insert_one(emp)
        print(f"  Created employee: {emp['employee_code']} — {emp['name']}")

    # Seed attendance records
    base_time = datetime.now(timezone.utc).replace(hour=8, minute=0, second=0, microsecond=0)
    attendances = [
        {
            "attendance_number": "ATT-20260301-0001",
            "employee_id": "EMP-001",
            "status": "checked_out",
            "check_in_time": base_time - timedelta(days=2),
            "check_out_time": base_time - timedelta(days=2) + timedelta(hours=8, minutes=30),
            "duration_minutes": 510.0,
            "notes": "Regular shift",
            "created_by": user_ids.get("employee", ""),
            "created_by_name": "John Worker",
            "version": 2,
        },
        {
            "attendance_number": "ATT-20260301-0002",
            "employee_id": "EMP-002",
            "status": "checked_out",
            "check_in_time": base_time - timedelta(days=2, hours=-1),
            "check_out_time": base_time - timedelta(days=2) + timedelta(hours=9),
            "duration_minutes": 480.0,
            "notes": None,
            "created_by": user_ids.get("hr_manager", ""),
            "created_by_name": "HR Manager",
            "version": 2,
        },
        {
            "attendance_number": "ATT-20260302-0001",
            "employee_id": "EMP-001",
            "status": "checked_in",
            "check_in_time": base_time - timedelta(days=1),
            "check_out_time": None,
            "duration_minutes": None,
            "notes": "Morning shift",
            "created_by": user_ids.get("employee", ""),
            "created_by_name": "John Worker",
            "version": 1,
        },
        {
            "attendance_number": "ATT-20260302-0002",
            "employee_id": "EMP-003",
            "status": "absent",
            "check_in_time": base_time - timedelta(days=1),
            "check_out_time": None,
            "duration_minutes": None,
            "notes": "No show — potential ghost employee flag",
            "created_by": user_ids.get("hr_manager", ""),
            "created_by_name": "HR Manager",
            "version": 1,
        },
        {
            "attendance_number": "ATT-20260303-0001",
            "employee_id": "EMP-002",
            "status": "checked_in",
            "check_in_time": base_time,
            "check_out_time": None,
            "duration_minutes": None,
            "notes": "Assembly line shift",
            "created_by": user_ids.get("hr_manager", ""),
            "created_by_name": "HR Manager",
            "version": 1,
        },
    ]

    for att in attendances:
        existing = await db.attendances.find_one(
            {"attendance_number": att["attendance_number"]}
        )
        if existing:
            print(f"  Attendance '{att['attendance_number']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        att["created_at"] = now
        att["updated_at"] = now
        await db.attendances.insert_one(att)
        print(f"  Created attendance: {att['attendance_number']} — {att['employee_id']} ({att['status']})")

    print("\n--- Seed Summary ---")
    print(f"Users: {await db.users.count_documents({})}")
    print(f"Employees: {await db.employees.count_documents({})}")
    print(f"Attendances: {await db.attendances.count_documents({})}")
    print("Seed completed successfully.")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
