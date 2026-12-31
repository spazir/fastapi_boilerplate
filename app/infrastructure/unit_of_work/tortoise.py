from types import TracebackType
from typing import Self

from tortoise.backends.base.client import BaseDBAsyncClient, TransactionContext
from tortoise.transactions import in_transaction

from app.application.ports.question_repository import QuestionRepository
from app.application.ports.unit_of_work import UnitOfWork
from app.infrastructure.repositories.tortoise_question_repository import (
    TortoiseQuestionRepository,
)


class TortoiseUnitOfWork(UnitOfWork):
    """
    پیاده‌سازی Unit of Work با تراکنش Tortoise.

    تراکنش با ورود به context باز می‌شود و با خروج موفق از context commit
    می‌شود. فراخوانی commit در این پیاده‌سازی، قصد ثبت موفق عملیات را اعلام
    می‌کند؛ commit فیزیکی را context manager تراکنش هنگام خروج انجام می‌دهد.
    اگر commit فراخوانی نشود، خروج عادی نیز به rollback تبدیل می‌شود.
    """

    def __init__(self) -> None:
        self._transaction_context: TransactionContext[BaseDBAsyncClient] | None = None
        self._committed = False
        self._questions: QuestionRepository

    @property
    def questions(self) -> QuestionRepository:
        return self._questions

    async def __aenter__(self) -> Self:
        self._transaction_context = in_transaction()
        connection = await self._transaction_context.__aenter__()
        self._questions = TortoiseQuestionRepository(connection)
        self._committed = False
        return self

    async def commit(self) -> None:
        """ثبت قصد commit؛ تراکنش واقعی هنگام خروج از context بسته می‌شود."""
        self._committed = True

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        assert self._transaction_context is not None

        if exc_type is None and not self._committed:
            # با القای خطا به context تراکنش، از commit ناخواسته جلوگیری می‌کنیم.
            rollback_error = RuntimeError(
                "UnitOfWork بدون فراخوانی commit از محدوده خارج شد؛ تراکنش لغو شد."
            )
            await self._transaction_context.__aexit__(
                RuntimeError, rollback_error, rollback_error.__traceback__
            )
            raise rollback_error

        await self._transaction_context.__aexit__(exc_type, exc, traceback)
