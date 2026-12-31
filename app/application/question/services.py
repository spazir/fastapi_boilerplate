from collections.abc import Callable

from app.application.ports.unit_of_work import UnitOfWork
from app.application.question.dto import CreateQuestion, QuestionView
from app.application.question.exceptions import QuestionNotFound
from app.domain.question.entities import Question


def _to_view(question: Question) -> QuestionView:
    """مرز تبدیل مدل دامنه به DTO خروجی."""
    assert question.id is not None
    return QuestionView(
        id=question.id,
        title=question.title,
        content=question.content,
        status=question.status,
        rejection_reason=question.rejection_reason,
        created_at=question.created_at,
        updated_at=question.updated_at,
    )


class QuestionService:
    """
    لایه سرویس (Service Layer): API برنامه برای موردهای کاربردی سؤال.

    این کلاس ترتیب گام‌ها را هماهنگ می‌کند، اما جزئیات HTTP و ORM را نمی‌شناسد.
    """

    def __init__(self, uow_factory: Callable[[], UnitOfWork]) -> None:
        # Factory به‌جای یک UoW ثابت تزریق می‌شود تا هر use case تراکنش مستقل داشته باشد.
        self._uow_factory = uow_factory

    async def create(self, command: CreateQuestion) -> QuestionView:
        question = Question(
            id=None,
            title=command.title.strip(),
            content=command.content.strip(),
        )
        async with self._uow_factory() as uow:
            saved = await uow.questions.add(question)
            await uow.commit()
        return _to_view(saved)

    async def approve(self, question_id: int) -> QuestionView:
        async with self._uow_factory() as uow:
            question = await uow.questions.get(question_id)
            if question is None:
                raise QuestionNotFound(f"سؤال با شناسه {question_id} پیدا نشد.")
            question.approve()
            await uow.questions.save(question)
            await uow.commit()
        return _to_view(question)

    async def reject(self, question_id: int, reason: str) -> QuestionView:
        async with self._uow_factory() as uow:
            question = await uow.questions.get(question_id)
            if question is None:
                raise QuestionNotFound(f"سؤال با شناسه {question_id} پیدا نشد.")
            question.reject(reason)
            await uow.questions.save(question)
            await uow.commit()
        return _to_view(question)

