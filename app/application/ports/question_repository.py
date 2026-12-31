from typing import Protocol

from app.domain.question.entities import Question


class QuestionRepository(Protocol):
    """
    درگاه (Port) موردنیاز لایه کاربردی.

    لایه کاربردی فقط این قرارداد را می‌شناسد و از Tortoise یا SQL اطلاعی ندارد.
    """

    async def get(self, question_id: int) -> Question | None: ...
    async def add(self, question: Question) -> Question: ...
    async def save(self, question: Question) -> None: ...
