from dataclasses import dataclass
from datetime import datetime

from app.domain.question.entities import QuestionStatus


@dataclass(frozen=True)
class QuestionView:
    """
    شیء انتقال داده (DTO) خروجی لایه کاربردی.

    DTO عمداً مستقل از مدل ORM است تا جزئیات دیتابیس به API نشت نکند.
    """

    id: int
    title: str
    content: str
    status: QuestionStatus
    rejection_reason: str | None
    created_at: datetime | None
    updated_at: datetime | None


@dataclass(frozen=True)
class CreateQuestion:
    title: str
    content: str


@dataclass(frozen=True)
class RejectQuestion:
    reason: str
