import datetime
from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from fake_api import app
from fake_api.database import Base, get_db
from fake_api.models.employee import EmployeeRecord

TEST_ENGINE = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestSession = sessionmaker(bind=TEST_ENGINE, autocommit=False, autoflush=False)


@pytest.fixture(autouse=True)
def _setup_db() -> Iterator[None]:
    Base.metadata.create_all(bind=TEST_ENGINE)
    yield
    Base.metadata.drop_all(bind=TEST_ENGINE)


@pytest.fixture
def db() -> Session:  # type: ignore[misc]
    session = TestSession()
    try:
        yield session  # type: ignore[misc]
    finally:
        session.close()


@pytest.fixture
def client(db: Session) -> TestClient:
    def _override_db() -> Iterator[Session]:
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = _override_db
    yield TestClient(app)  # type: ignore[misc]
    app.dependency_overrides.clear()


def _make_record(**overrides: Any) -> EmployeeRecord:
    defaults = {
        "client_id": 1,
        "employee_id": 1,
        "first_name": "Jane",
        "last_name": "Doe",
        "gender": "Female",
        "date_of_birth": datetime.date(1990, 1, 1),
        "hire_date": datetime.date(2020, 1, 1),
        "address_line_1": "123 High St",
        "address_line_2": None,
        "city": "London",
        "county": "Greater London",
        "postcode": "SW1A 1AA",
        "phone_number": "07700 900000",
        "date": datetime.date(2024, 6, 15),
        "hours_worked": 8.0,
        "daily_rate_gbp": 250.0,
    }
    defaults.update(overrides)
    return EmployeeRecord(**defaults)


@pytest.fixture
def sample_records(db: Session) -> list[EmployeeRecord]:
    records = [
        _make_record(client_id=1, employee_id=1, date=datetime.date(2024, 1, 1)),
        _make_record(client_id=1, employee_id=1, date=datetime.date(2024, 1, 2)),
        _make_record(client_id=1, employee_id=1, date=datetime.date(2024, 6, 15)),
        _make_record(client_id=1, employee_id=2, first_name="John", date=datetime.date(2024, 1, 1)),
        _make_record(
            client_id=1, employee_id=2, first_name="John", date=datetime.date(2024, 3, 10)
        ),
        _make_record(client_id=2, employee_id=1, first_name="Alex", date=datetime.date(2024, 1, 3)),
    ]
    db.add_all(records)
    db.commit()
    return records
