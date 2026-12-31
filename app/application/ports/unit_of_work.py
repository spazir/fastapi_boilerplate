from abc import ABC, abstractmethod
from types import TracebackType
from typing import Self

from app.application.ports.question_repository import QuestionRepository


class UnitOfWork(ABC):
    """قرارداد مرز تراکنش و دسترسی به مخزن‌ها."""

    @property
    @abstractmethod
    def questions(self) -> QuestionRepository:
        raise NotImplementedError

    @abstractmethod
    async def __aenter__(self) -> Self:
        raise NotImplementedError

    @abstractmethod
    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool | None:
        raise NotImplementedError

    @abstractmethod
    async def commit(self) -> None:
        raise NotImplementedError
