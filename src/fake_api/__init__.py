import logging

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from fake_api.routes import employee_router

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Fake Employee API",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)
app.include_router(employee_router)


@app.get("/ping")
async def ping() -> dict[str, str]:
    return {"status": "ok"}


@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError) -> JSONResponse:
    cause = getattr(exc, "orig", exc)
    logger.error(
        "[%s %s] Database error (%s): %s",
        request.method,
        request.url.path,
        type(cause).__name__,
        cause,
    )
    return JSONResponse(status_code=500, content={"detail": "Database error. Check server logs."})


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.error(
        "[%s %s] Unhandled %s: %s", request.method, request.url.path, type(exc).__name__, exc
    )
    return JSONResponse(status_code=500, content={"detail": "Internal server error."})


def main() -> None:
    from fake_api.settings import get_settings  # noqa: PLC0415

    settings = get_settings()
    uvicorn.run("fake_api:app", host=settings.host, port=settings.port, reload=True)
