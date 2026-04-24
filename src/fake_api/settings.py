from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    host: str = "0.0.0.0"  # noqa: S104
    port: int = 8000
    database_url: str = "sqlite:///data/employees.db"
    num_clients: int = 2
    num_employees: int = 10
    years_of_data: int = 10


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
