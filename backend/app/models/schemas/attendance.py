from pydantic import BaseModel, Field
from typing import Optional


class CheckInSchema(BaseModel):
    employee_id: str = Field(..., min_length=1)
    notes: Optional[str] = Field(None, max_length=500)


class CheckOutSchema(BaseModel):
    version: int


class AttendanceUpdateSchema(BaseModel):
    status: Optional[str] = Field(None, pattern="^(checked_in|checked_out|absent)$")
    notes: Optional[str] = Field(None, max_length=500)
    version: int


class AttendanceListParams(BaseModel):
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)
    status: Optional[str] = None
    employee_id: Optional[str] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    search: Optional[str] = None
