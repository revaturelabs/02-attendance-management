from datetime import datetime
from app.dao.attendance_dao import AttendanceDAO
from app.exceptions import (
    ResourceNotFoundException,
    ConflictException,
    ValidationException,
    ForbiddenException,
)
from app.utils.id_generator import generate_attendance_number
from app.utils.date_utils import utc_now
from app.logger import get_logger

logger = get_logger(__name__)


class AttendanceService:
    def __init__(self, dao: AttendanceDAO):
        self.dao = dao

    async def check_in(self, data: dict, user: dict) -> dict:
        employee_id = data["employee_id"]
        logger.info(f"Check-in attempt | employee_id={employee_id} user={user['_id']}")

        # Cannot check in twice without checking out first
        active = await self.dao.find_active_checkin(employee_id)
        if active:
            logger.warning(f"Already checked in | employee_id={employee_id}")
            raise ValidationException(
                "Cannot check in twice without checking out first. "
                f"Employee '{employee_id}' is already checked in."
            )

        attendance_number = generate_attendance_number()
        while await self.dao.find_by_attendance_number_exists(attendance_number):
            attendance_number = generate_attendance_number()

        now = utc_now()
        attendance_doc = {
            "attendance_number": attendance_number,
            "employee_id": employee_id,
            "status": "checked_in",
            "check_in_time": now,
            "check_out_time": None,
            "duration_minutes": None,
            "notes": data.get("notes"),
            "created_by": user["_id"],
            "created_by_name": user.get("name", ""),
            "version": 1,
            "created_at": now,
            "updated_at": now,
        }
        result = await self.dao.create(attendance_doc)
        logger.info(f"Check-in recorded | attendance_number={attendance_number}")
        return self._serialize(result)

    async def check_out(self, attendance_id: str, data: dict, user: dict) -> dict:
        logger.info(f"Check-out attempt | id={attendance_id} user={user['_id']}")
        version = data["version"]

        existing = await self.dao.find_by_id(attendance_id)
        if not existing:
            logger.warning(f"Attendance not found for check-out | id={attendance_id}")
            raise ResourceNotFoundException("Attendance", attendance_id)

        if existing["status"] != "checked_in":
            raise ValidationException(
                "Can only check out from 'checked_in' status. "
                f"Current status is '{existing['status']}'."
            )

        now = utc_now()
        check_in_time = existing["check_in_time"]
        if check_in_time.tzinfo is None:
            from datetime import timezone
            check_in_time = check_in_time.replace(tzinfo=timezone.utc)
        duration_minutes = round((now - check_in_time).total_seconds() / 60, 2)

        update_data = {
            "status": "checked_out",
            "check_out_time": now,
            "duration_minutes": duration_minutes,
            "updated_at": now,
        }

        result = await self.dao.update(attendance_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={attendance_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Check-out recorded | id={attendance_id} duration={duration_minutes}min")
        return self._serialize(result)

    async def get_attendance(self, attendance_id: str) -> dict:
        logger.info(f"Fetching attendance | id={attendance_id}")
        attendance = await self.dao.find_by_id(attendance_id)
        if not attendance:
            logger.warning(f"Attendance not found | id={attendance_id}")
            raise ResourceNotFoundException("Attendance", attendance_id)
        return self._serialize(attendance)

    async def list_attendances(
        self,
        page: int,
        limit: int,
        status: str | None = None,
        employee_id: str | None = None,
        date_from: str | None = None,
        date_to: str | None = None,
        search: str | None = None,
        user: dict | None = None,
    ) -> tuple[list[dict], int]:
        logger.info(f"Listing attendances | page={page} limit={limit} status={status}")
        filter_dict: dict = {}

        # Business rule: employees see only their own records
        if user and user.get("role") == "employee":
            filter_dict["employee_id"] = user["_id"]
        elif employee_id:
            filter_dict["employee_id"] = employee_id

        if status:
            filter_dict["status"] = status
        if date_from:
            filter_dict.setdefault("check_in_time", {})["$gte"] = datetime.fromisoformat(date_from)
        if date_to:
            filter_dict.setdefault("check_in_time", {})["$lte"] = datetime.fromisoformat(date_to)
        if search:
            filter_dict["$or"] = [
                {"attendance_number": {"$regex": search, "$options": "i"}},
                {"employee_id": {"$regex": search, "$options": "i"}},
                {"notes": {"$regex": search, "$options": "i"}},
            ]

        skip = (page - 1) * limit
        attendances = await self.dao.find_many(filter_dict, skip, limit)
        total = await self.dao.count(filter_dict)
        return [self._serialize(a) for a in attendances], total

    async def update_attendance(self, attendance_id: str, data: dict, user: dict) -> dict:
        logger.info(f"Updating attendance | id={attendance_id} user={user['_id']}")
        version = data.pop("version")
        existing = await self.dao.find_by_id(attendance_id)
        if not existing:
            logger.warning(f"Attendance not found for update | id={attendance_id}")
            raise ResourceNotFoundException("Attendance", attendance_id)

        update_data = {k: v for k, v in data.items() if v is not None}
        update_data["updated_at"] = utc_now()

        result = await self.dao.update(attendance_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={attendance_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Attendance updated | id={attendance_id}")
        return self._serialize(result)

    @staticmethod
    def _serialize(doc: dict) -> dict:
        doc["_id"] = str(doc["_id"])
        if doc.get("created_at"):
            doc["created_at"] = doc["created_at"].isoformat()
        if doc.get("updated_at"):
            doc["updated_at"] = doc["updated_at"].isoformat()
        if doc.get("check_in_time"):
            doc["check_in_time"] = doc["check_in_time"].isoformat()
        if doc.get("check_out_time"):
            doc["check_out_time"] = doc["check_out_time"].isoformat()
        return doc
