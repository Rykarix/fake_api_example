import datetime

from sqlalchemy.orm import Session

from fake_api.models.employee import EmployeeRecord
from fake_api.repositories.employee import EmployeeRepository


def test_get_employees_returns_all(db: Session, sample_records: list[EmployeeRecord]):
    repo = EmployeeRepository(db)
    rows, total = repo.get_employees()
    assert total == 5
    assert len(rows) == 5


def test_get_employees_date_filter(db: Session, sample_records: list[EmployeeRecord]):
    repo = EmployeeRepository(db)
    rows, total = repo.get_employees(
        start_date=datetime.date(2024, 1, 2),
        end_date=datetime.date(2024, 3, 10),
    )
    assert total == 2
    assert len(rows) == 2


def test_get_employees_pagination(db: Session, sample_records: list[EmployeeRecord]):
    repo = EmployeeRepository(db)
    rows_p1, total = repo.get_employees(page=1, page_size=2)
    rows_p2, _ = repo.get_employees(page=2, page_size=2)
    assert total == 5
    assert len(rows_p1) == 2
    assert len(rows_p2) == 2


def test_get_employees_empty(db: Session):
    repo = EmployeeRepository(db)
    rows, total = repo.get_employees()
    assert total == 0
    assert rows == []
