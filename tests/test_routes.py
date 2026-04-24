from fastapi.testclient import TestClient

from fake_api.models.employee import EmployeeRecord


def test_ping(client: TestClient):
    resp = client.get("/ping")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_docs_available(client: TestClient):
    resp = client.get("/docs")
    assert resp.status_code == 200
    assert "text/html" in resp.headers.get("content-type", "")


def test_redoc_available(client: TestClient):
    resp = client.get("/redoc")
    assert resp.status_code == 200
    assert "text/html" in resp.headers.get("content-type", "")


def test_get_employees_returns_200(client: TestClient, sample_records: list[EmployeeRecord]):
    resp = client.get("/employees")
    assert resp.status_code == 200
    body = resp.json()
    assert "items" in body
    assert "pageSize" in body
    assert "totalPages" in body
    assert body["total"] == 6


def test_get_employees_with_date_filter(client: TestClient, sample_records: list[EmployeeRecord]):
    resp = client.get("/employees?startDate=2024-01-02&endDate=2024-03-10")
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 3


def test_get_employees_with_client_filter(client: TestClient, sample_records: list[EmployeeRecord]):
    resp = client.get("/employees?clientId=2")
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 1
    assert body["items"][0]["clientId"] == 2


def test_get_employees_pagination(client: TestClient, sample_records: list[EmployeeRecord]):
    resp = client.get("/employees?page=1&pageSize=2")
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["items"]) == 2
    assert body["totalPages"] == 3


def test_get_employees_camel_case_keys(client: TestClient, sample_records: list[EmployeeRecord]):
    resp = client.get("/employees?pageSize=1")
    assert resp.status_code == 200
    item = resp.json()["items"][0]
    assert "clientId" in item
    assert "firstName" in item
    assert "lastName" in item
    assert "employeeId" in item
    assert "hoursWorked" in item
    assert "dailyRateGbp" in item
    assert "yearsEmployed" in item


def test_get_employees_empty_db(client: TestClient):
    resp = client.get("/employees")
    assert resp.status_code == 200
    body = resp.json()
    assert body["items"] == []
    assert body["total"] == 0
