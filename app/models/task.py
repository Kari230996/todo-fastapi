from datetime import datetime
from typing import Optional, TYPE_CHECKING

from sqlalchemy import ForeignKey, String, DateTime, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base

if TYPE_CHECKING:
    from app.models.project import Project


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(255), nullable=False)

    note: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    start_time: Mapped[Optional[datetime]] = mapped_column(
        DateTime, nullable=True
    )

    end_time: Mapped[Optional[datetime]] = mapped_column(
        DateTime, nullable=True
    )

    priority: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )

    is_completed: Mapped[bool] = mapped_column(
        Boolean, default=False
    )

    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id")
    )

    project: Mapped["Project"] = relationship(
        back_populates="tasks"
    )
