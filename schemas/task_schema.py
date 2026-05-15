import math
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class TaskBase(BaseModel):
    title: str = Field(min_length=2, max_length=255)
    description: Optional[str] = None


class TaskCreate(TaskBase):
    pass


class TaskUpdate(TaskBase):
    pass


class TaskDeleteBody(BaseModel):
    ids: List[int] = Field(min_length=1)


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    created_at: datetime
    updated_at: datetime


class SingleTaskResponse(BaseModel):
    data: TaskResponse


class DeleteResult(BaseModel):
    requested: int
    deleted: int


class DeleteTaskResponse(BaseModel):
    data: DeleteResult


class PaginationMeta(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    current_page: int
    per_page: int
    total: int
    last_page: int
    from_item: Optional[int] = Field(default=None, alias="from")
    to: Optional[int] = None
    has_next_page: bool
    has_previous_page: bool

    @staticmethod
    def build(page: int, limit: int, total: int) -> "PaginationMeta":
        last_page = max(1, math.ceil(total / limit))
        from_item = (page - 1) * limit + 1 if total > 0 else None
        to_item   = min(page * limit, total) if total > 0 else None
        return PaginationMeta(
            current_page=page,
            per_page=limit,
            total=total,
            last_page=last_page,
            from_item=from_item,
            to=to_item,
            has_next_page=page < last_page,
            has_previous_page=page > 1,
        )


class PaginatedTaskResponse(BaseModel):
    data: List[TaskResponse]
    meta: PaginationMeta
