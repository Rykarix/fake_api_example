import datetime

from pydantic import BaseModel, ConfigDict, Field


class EmployeeRow(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int = Field(serialization_alias="id")
    client_id: int = Field(serialization_alias="clientId")
    employee_id: int = Field(serialization_alias="employeeId")
    first_name: str = Field(serialization_alias="firstName")
    last_name: str = Field(serialization_alias="lastName")
    gender: str = Field(serialization_alias="gender")
    date_of_birth: datetime.date = Field(serialization_alias="dateOfBirth")
    hire_date: datetime.date = Field(serialization_alias="hireDate")
    address_line_1: str = Field(serialization_alias="addressLine1")
    address_line_2: str | None = Field(serialization_alias="addressLine2")
    city: str = Field(serialization_alias="city")
    county: str = Field(serialization_alias="county")
    postcode: str = Field(serialization_alias="postcode")
    phone_number: str = Field(serialization_alias="phoneNumber")
    date: datetime.date = Field(serialization_alias="date")
    hours_worked: float = Field(serialization_alias="hoursWorked")
    daily_rate_gbp: float = Field(serialization_alias="dailyRateGbp")
    age: int = Field(serialization_alias="age")
    years_employed: int = Field(serialization_alias="yearsEmployed")

    @classmethod
    def from_record(cls, record: object) -> "EmployeeRow":
        dob = record.date_of_birth  # type: ignore[attr-defined]
        hire = record.hire_date  # type: ignore[attr-defined]
        row_date = record.date  # type: ignore[attr-defined]

        age = (row_date - dob).days // 365
        years_employed = (row_date - hire).days // 365

        return cls.model_validate(
            {
                **{
                    c: getattr(record, c)
                    for c in cls.model_fields
                    if c not in ("age", "years_employed")
                },
                "age": age,
                "years_employed": years_employed,
            }
        )
