import math
from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class PaginatedResponse[T](BaseModel):
    items: list[T]
    page: int = Field(serialization_alias="page")
    page_size: int = Field(serialization_alias="pageSize")
    total: int = Field(serialization_alias="total")
    total_pages: int = Field(serialization_alias="totalPages")

    @classmethod
    def create(
        cls,
        items: list[T],
        total: int,
        page: int,
        page_size: int,
    ) -> "PaginatedResponse[T]":
        return cls(
            items=items,
            page=page,
            page_size=page_size,
            total=total,
            total_pages=math.ceil(total / page_size) if page_size > 0 else 0,
        )
