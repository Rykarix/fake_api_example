import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from fake_api.database import get_db
from fake_api.repositories.employee import EmployeeRepository
from fake_api.schemas.employee import EmployeeRow
from fake_api.schemas.pagination import PaginatedResponse

router = APIRouter(tags=["employees"])


@router.get("/employees")
def get_employees(
    *,
    db: Annotated[Session, Depends(get_db)],
    client_id: Annotated[int | None, Query(alias="clientId")] = None,
    start_date: Annotated[datetime.date | None, Query(alias="startDate")] = None,
    end_date: Annotated[datetime.date | None, Query(alias="endDate")] = None,
    page: Annotated[int, Query(ge=1)] = 1,
    page_size: Annotated[int, Query(ge=1, le=1000, alias="pageSize")] = 50,
) -> PaginatedResponse[EmployeeRow]:
    repo = EmployeeRepository(db)
    rows, total = repo.get_employees(
        client_id=client_id,
        start_date=start_date,
        end_date=end_date,
        page=page,
        page_size=page_size,
    )
    items = [EmployeeRow.from_record(r) for r in rows]
    return PaginatedResponse.create(items=items, total=total, page=page, page_size=page_size)
