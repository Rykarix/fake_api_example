import datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from fake_api.models.employee import EmployeeRecord


class EmployeeRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_employees(
        self,
        client_id: int | None = None,
        start_date: datetime.date | None = None,
        end_date: datetime.date | None = None,
        page: int = 1,
        page_size: int = 50,
    ) -> tuple[list[EmployeeRecord], int]:
        query = select(EmployeeRecord)

        if client_id is not None:
            query = query.where(EmployeeRecord.client_id == client_id)
        if start_date is not None:
            query = query.where(EmployeeRecord.date >= start_date)
        if end_date is not None:
            query = query.where(EmployeeRecord.date <= end_date)

        total: int = self.db.scalar(select(func.count()).select_from(query.subquery())) or 0

        offset = (page - 1) * page_size
        rows = list(
            self.db.scalars(
                query.order_by(
                    EmployeeRecord.client_id.asc(),
                    EmployeeRecord.employee_id.asc(),
                    EmployeeRecord.date.asc(),
                )
                .offset(offset)
                .limit(page_size)
            ).all()
        )

        return rows, total
