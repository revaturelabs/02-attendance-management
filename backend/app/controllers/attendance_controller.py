from motor.motor_asyncio import AsyncIOMotorDatabase
from app.services.attendance_service import AttendanceService
from app.dao.attendance_dao import AttendanceDAO
from app.models.schemas.attendance import (
    CheckInSchema,
    CheckOutSchema,
    AttendanceUpdateSchema,
    AttendanceListParams,
)
from app.utils.response_utils import success_response, paginated_response
from app.logger import get_logger

logger = get_logger(__name__)


class AttendanceController:
    def __init__(self, db: AsyncIOMotorDatabase):
        dao = AttendanceDAO(db)
        self.service = AttendanceService(dao)

    async def check_in(self, data: CheckInSchema, user: dict) -> dict:
        logger.info(f"Controller: check_in | user={user['_id']}")
        attendance = await self.service.check_in(data.model_dump(), user)
        return success_response(attendance, "Check-in recorded successfully")

    async def check_out(self, attendance_id: str, data: CheckOutSchema, user: dict) -> dict:
        logger.info(f"Controller: check_out | id={attendance_id} user={user['_id']}")
        attendance = await self.service.check_out(attendance_id, data.model_dump(), user)
        return success_response(attendance, "Check-out recorded successfully")

    async def get_attendance(self, attendance_id: str, user: dict) -> dict:
        logger.info(f"Controller: get_attendance | id={attendance_id} user={user['_id']}")
        attendance = await self.service.get_attendance(attendance_id)
        return success_response(attendance)

    async def list_attendances(self, params: AttendanceListParams, user: dict) -> dict:
        logger.info(f"Controller: list_attendances | user={user['_id']} page={params.page}")
        attendances, total = await self.service.list_attendances(
            page=params.page,
            limit=params.limit,
            status=params.status,
            employee_id=params.employee_id,
            date_from=params.date_from,
            date_to=params.date_to,
            search=params.search,
            user=user,
        )
        return paginated_response(attendances, total, params.page, params.limit)

    async def update_attendance(
        self, attendance_id: str, data: AttendanceUpdateSchema, user: dict
    ) -> dict:
        logger.info(f"Controller: update_attendance | id={attendance_id} user={user['_id']}")
        attendance = await self.service.update_attendance(
            attendance_id, data.model_dump(), user
        )
        return success_response(attendance, "Attendance updated successfully")
