import datetime

from fake_api.schemas.employee import EmployeeRow
from fake_api.schemas.pagination import PaginatedResponse


def test_employee_row_camel_case_aliases():
    row = EmployeeRow(
        id=1,
        client_id=1,
        employee_id=1,
        first_name="Jane",
        last_name="Doe",
        gender="Female",
        date_of_birth=datetime.date(1990, 1, 1),
        hire_date=datetime.date(2020, 1, 1),
        address_line_1="123 High St",
        address_line_2=None,
        city="London",
        county="Greater London",
        postcode="SW1A 1AA",
        phone_number="07700 900000",
        date=datetime.date(2024, 6, 15),
        hours_worked=8.0,
        daily_rate_gbp=250.0,
        age=34,
        years_employed=4,
    )
    dumped = row.model_dump(by_alias=True)
    assert "clientId" in dumped
    assert "firstName" in dumped
    assert "lastName" in dumped
    assert "employeeId" in dumped
    assert "addressLine1" in dumped
    assert "hoursWorked" in dumped
    assert "dailyRateGbp" in dumped
    assert "dateOfBirth" in dumped
    assert "hireDate" in dumped
    assert "phoneNumber" in dumped
    assert "yearsEmployed" in dumped


def test_employee_row_age_computation():
    row = EmployeeRow(
        id=1,
        client_id=1,
        employee_id=1,
        first_name="Jane",
        last_name="Doe",
        gender="Female",
        date_of_birth=datetime.date(1990, 1, 1),
        hire_date=datetime.date(2020, 1, 1),
        address_line_1="x",
        address_line_2=None,
        city="x",
        county="x",
        postcode="x",
        phone_number="x",
        date=datetime.date(2024, 6, 15),
        hours_worked=0,
        daily_rate_gbp=0,
        age=34,
        years_employed=4,
    )
    assert row.age == 34
    assert row.years_employed == 4


def test_paginated_response_total_pages():
    resp = PaginatedResponse[int].create(items=[1, 2, 3], total=10, page=1, page_size=3)
    assert resp.total_pages == 4
    assert resp.page == 1
    assert resp.total == 10
    assert len(resp.items) == 3


def test_paginated_response_camel_aliases():
    resp = PaginatedResponse[int].create(items=[], total=0, page=1, page_size=10)
    dumped = resp.model_dump(by_alias=True)
    assert "pageSize" in dumped
    assert "totalPages" in dumped
