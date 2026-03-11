from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional
from app.database import get_db
from app.utils.auth import get_current_user
from app.controllers.attendance_controller import AttendanceController
from app.models.schemas.attendance import (
    CheckInSchema,
    CheckOutSchema,
    AttendanceUpdateSchema,
    AttendanceListParams,
)

router = APIRouter(prefix="/attendances", tags=["Attendances"])


@router.post("/check-in")
async def check_in(
    body: CheckInSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AttendanceController(db)
    return await controller.check_in(body, current_user)


@router.post("/{attendance_id}/check-out")
async def check_out(
    attendance_id: str,
    body: CheckOutSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AttendanceController(db)
    return await controller.check_out(attendance_id, body, current_user)


@router.get("")
async def list_attendances(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[str] = Query(None),
    employee_id: Optional[str] = Query(None),
    date_from: Optional[str] = Query(None),
    date_to: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    params = AttendanceListParams(
        page=page,
        limit=limit,
        status=status,
        employee_id=employee_id,
        date_from=date_from,
        date_to=date_to,
        search=search,
    )
    controller = AttendanceController(db)
    return await controller.list_attendances(params, current_user)


@router.get("/{attendance_id}")
async def get_attendance(
    attendance_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AttendanceController(db)
    return await controller.get_attendance(attendance_id, current_user)


@router.put("/{attendance_id}")
async def update_attendance(
    attendance_id: str,
    body: AttendanceUpdateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AttendanceController(db)
    return await controller.update_attendance(attendance_id, body, current_user)


# --- UC-03 Stub: Generate Attendance Report ---
@router.get("/reports/generate")
async def generate_attendance_report():
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


# --- UC-04 Stub: Payroll Summary ---
@router.get("/reports/payroll")
async def payroll_summary():
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )
