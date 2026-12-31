from tortoise.backends.base.client import BaseDBAsyncClient

from app.application.ports.question_repository import QuestionRepository
from app.domain.question.entities import Question, QuestionStatus
from app.infrastructure.database.models.question import QuestionRecord


def to_domain(record: QuestionRecord) -> Question:
    """تبدیل رکورد ORM به مدل مستقل دامنه."""
    return Question(
        id=record.id,
        title=record.title,
        content=record.content,
        status=QuestionStatus(record.status),
        rejection_reason=record.rejection_reason,
        created_at=record.created_at,
        updated_at=record.updated_at,
    )


class TortoiseQuestionRepository(QuestionRepository):
    """
    پیاده‌سازی درگاه مخزن با Tortoise ORM.

    connection تراکنشی از Unit of Work تزریق می‌شود تا تمام عملیات این مخزن
    در همان تراکنش اجرا شوند.
    """

    def __init__(self, connection: BaseDBAsyncClient) -> None:
        self._connection = connection

    async def get(self, question_id: int) -> Question | None:
        # using_db متصل می‌کند QuerySet را به اتصال تراکنشی جاری؛
        # await در first باعث اجرای واقعی SQL می‌شود.
        record = await (
            QuestionRecord.filter(id=question_id)
            .using_db(self._connection)
            .first()
        )
        return to_domain(record) if record else None

    async def add(self, question: Question) -> Question:
        record = await QuestionRecord.create(
            title=question.title,
            content=question.content,
            status=question.status.value,
            rejection_reason=question.rejection_reason,
            using_db=self._connection,
        )
        return to_domain(record)

    async def save(self, question: Question) -> None:
        if question.id is None:
            raise ValueError("برای ذخیره تغییرات، شناسه سؤال لازم است.")

        # update یک QuerySet می‌سازد؛ await آن دستور UPDATE را اجرا می‌کند.
        await (
            QuestionRecord.filter(id=question.id)
            .using_db(self._connection)
            .update(
                title=question.title,
                content=question.content,
                status=question.status.value,
                rejection_reason=question.rejection_reason,
            )
        )
