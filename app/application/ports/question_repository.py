from abc import ABC, abstractmethod

from app.domain.question.entities import Question


class QuestionRepository(ABC):
    """
    درگاه (Port) موردنیاز لایه کاربردی.

    لایه کاربردی فقط این قرارداد را می‌شناسد و از Tortoise یا SQL اطلاعی ندارد.
    """

    @abstractmethod
    async def get(self, question_id: int) -> Question | None:
        raise NotImplementedError

    @abstractmethod
    async def add(self, question: Question) -> Question:
        raise NotImplementedError

    @abstractmethod
    async def save(self, question: Question) -> None:
        raise NotImplementedError
