import datetime

from sqlalchemy import Date, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from fake_api.database import Base


class EmployeeRecord(Base):
    __tablename__ = "employee_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    client_id: Mapped[int] = mapped_column(Integer, index=True)
    employee_id: Mapped[int] = mapped_column(Integer, index=True)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[str] = mapped_column(String)
    gender: Mapped[str] = mapped_column(String)
    date_of_birth: Mapped[datetime.date] = mapped_column(Date)
    hire_date: Mapped[datetime.date] = mapped_column(Date)
    address_line_1: Mapped[str] = mapped_column(String)
    address_line_2: Mapped[str | None] = mapped_column(String, nullable=True)
    city: Mapped[str] = mapped_column(String)
    county: Mapped[str] = mapped_column(String)
    postcode: Mapped[str] = mapped_column(String)
    phone_number: Mapped[str] = mapped_column(String)
    date: Mapped[datetime.date] = mapped_column(Date, index=True)
    hours_worked: Mapped[float] = mapped_column(Float)
    daily_rate_gbp: Mapped[float] = mapped_column(Float)
