from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, model_validator


class TaskBase(BaseModel):
    title: str = Field(..., example="Купить продукты")
    note: Optional[str] = Field(
        default=None,
        example="Молоко, хлеб, фрукты",
    )

    start_time: Optional[datetime] = Field(
        default=None,
        example="2026-02-26 18:00:00",
    )

    end_time: Optional[datetime] = Field(
        default=None,
        example="2026-02-26 19:00:00",
    )

    priority: Optional[int] = Field(
        default=0,
        ge=0,
        le=5,
        example=1,
    )

    @model_validator(mode="after")
    def validate_time(self):
        if self.start_time and self.end_time:
            if self.end_time < self.start_time:
                raise ValueError(
                    "end_time не может быть раньше start_time"
                )
        return self


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    note: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    priority: Optional[int] = Field(default=None, ge=0, le=5)
    is_completed: Optional[bool] = None

    @model_validator(mode="after")
    def validate_time(self):
        if self.start_time and self.end_time:
            if self.end_time < self.start_time:
                raise ValueError(
                    "end_time не может быть раньше start_time"
                )
        return self


class TaskRead(TaskBase):
    id: int
    is_completed: bool
    project_id: int

    class Config:
        from_attributes = True
