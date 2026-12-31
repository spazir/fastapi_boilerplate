from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum

from app.domain.question.exceptions import EmptyRejectionReason, InvalidQuestionTransition


class QuestionStatus(StrEnum):
    """وضعیت‌های مجاز چرخه‌عمر سؤال."""

    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


@dataclass
class Question:
    """
    مدل دامنه (Domain Model) سؤال.

    این کلاس مستقل از FastAPI و Tortoise است؛ بنابراین قواعد کسب‌وکار را می‌توان
    بدون راه‌اندازی وب‌سرور یا پایگاه داده آزمایش کرد.
    """

    id: int | None
    title: str
    content: str
    status: QuestionStatus = QuestionStatus.PENDING
    rejection_reason: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    def approve(self) -> None:
        """سؤال در انتظار بررسی را تأیید می‌کند؛ وضعیت نهایی دوباره تغییر نمی‌کند."""
        if self.status is not QuestionStatus.PENDING:
            raise InvalidQuestionTransition(
                f"تأیید سؤال با وضعیت فعلی «{self.status}» مجاز نیست."
            )
        self.status = QuestionStatus.APPROVED
        self.rejection_reason = None
        self.updated_at = datetime.now(timezone.utc)

    def reject(self, reason: str) -> None:
        """سؤال را با دلیل معتبر رد می‌کند."""
        normalized_reason = reason.strip()
        if not normalized_reason:
            raise EmptyRejectionReason("برای رد سؤال باید دلیل مشخصی ثبت شود.")
        if self.status is not QuestionStatus.PENDING:
            raise InvalidQuestionTransition(
                f"رد سؤال با وضعیت فعلی «{self.status}» مجاز نیست."
            )
        self.status = QuestionStatus.REJECTED
        self.rejection_reason = normalized_reason
        self.updated_at = datetime.now(timezone.utc)
