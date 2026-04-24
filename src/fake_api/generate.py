"""Generate fake employee data and seed SQLite database.

Run via: uv run generate-data
"""

import datetime
import random
from pathlib import Path
from typing import Any

from faker import Faker
from sqlalchemy.orm import Session

from fake_api.database import Base, SessionLocal, engine
from fake_api.models.employee import EmployeeRecord
from fake_api.settings import get_settings

fake = Faker("en_GB")
BATCH_SIZE = 5000


def _generate_employee_static(
    client_id: int, employee_id: int, hire_date: datetime.date
) -> dict[str, Any]:
    dob = fake.date_of_birth(minimum_age=20, maximum_age=65)
    return {
        "client_id": client_id,
        "employee_id": employee_id,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "gender": random.choice(["Male", "Female", "Non-binary"]),  # noqa: S311
        "date_of_birth": dob,
        "hire_date": hire_date,
        "address_line_1": fake.street_address(),
        "address_line_2": fake.secondary_address() if random.random() < 0.3 else None,  # noqa: S311
        "city": fake.city(),
        "county": fake.county(),
        "postcode": fake.postcode(),
        "phone_number": fake.phone_number(),
    }


def _generate_daily_rows(
    static: dict[str, Any],
    start: datetime.date,
    end: datetime.date,
) -> list[EmployeeRecord]:
    rows: list[EmployeeRecord] = []
    current = start
    while current <= end:
        rows.append(
            EmployeeRecord(
                **static,
                date=current,
                hours_worked=round(random.uniform(0, 24), 2),  # noqa: S311
                daily_rate_gbp=round(random.uniform(80, 500), 2),  # noqa: S311
            )
        )
        current += datetime.timedelta(days=1)
    return rows


def seed(db: Session, num_clients: int, num_employees: int, years: int) -> None:
    today = datetime.datetime.now(tz=datetime.UTC).date()
    data_start = today - datetime.timedelta(days=years * 365)

    batch: list[EmployeeRecord] = []

    for client_id in range(1, num_clients + 1):
        for emp_id in range(1, num_employees + 1):
            hire_offset = random.randint(0, years * 365)  # noqa: S311
            hire_date = data_start + datetime.timedelta(days=hire_offset)
            row_start = max(data_start, hire_date)

            static = _generate_employee_static(client_id, emp_id, hire_date)
            rows = _generate_daily_rows(static, row_start, today)
            batch.extend(rows)

            if len(batch) >= BATCH_SIZE:
                db.add_all(batch)
                db.flush()
                batch = []

    if batch:
        db.add_all(batch)

    db.commit()


def main() -> None:
    settings = get_settings()

    db_path = settings.database_url.replace("sqlite:///", "")
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        seed(db, settings.num_clients, settings.num_employees, settings.years_of_data)
        db.query(EmployeeRecord).count()
    finally:
        db.close()


if __name__ == "__main__":
    main()
