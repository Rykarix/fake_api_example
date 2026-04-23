import uvicorn
from fastapi import FastAPI

from fake_api.routes import employee_router

app = FastAPI(title="Fake Employee API")
app.include_router(employee_router)


def main() -> None:
    from fake_api.settings import get_settings  # noqa: PLC0415

    settings = get_settings()
    uvicorn.run("fake_api:app", host=settings.host, port=settings.port, reload=True)
