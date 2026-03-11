from typing import Any


def success_response(data: Any, message: str = "OK") -> dict:
    return {"success": True, "data": data, "message": message}


def paginated_response(data: list, total: int, page: int, limit: int) -> dict:
    return {
        "success": True,
        "data": data,
        "pagination": {"total": total, "page": page, "limit": limit},
    }
