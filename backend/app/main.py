from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.database import connect_db, disconnect_db, init_indexes
from app.exceptions import AppException
from app.api.v1.router import api_router
from app.config import settings
from app.logger import get_logger

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = await connect_db()
    await init_indexes(db)
    logger.info(f"Application started | env={settings.app_env}")
    yield
    await disconnect_db()
    logger.info("Application shutdown")


app = FastAPI(title="Attendance Management API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_list(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(AppException)
async def handle_app_exception(request: Request, exc: AppException):
    logger.error(f"{exc.error_code}: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error_code": exc.error_code,
            "message": exc.message,
        },
    )


app.include_router(api_router, prefix="/api/v1")
