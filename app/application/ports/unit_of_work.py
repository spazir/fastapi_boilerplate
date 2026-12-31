from types import TracebackType
from typing import Protocol

from app.application.ports.question_repository import QuestionRepository


class UnitOfWork(Protocol):
    """قرارداد مرز تراکنش و دسترسی به مخزن‌ها."""

    questions: QuestionRepository

    async def __aenter__(self) -> "UnitOfWork": ...
    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool | None: ...
    async def commit(self) -> None: ...
