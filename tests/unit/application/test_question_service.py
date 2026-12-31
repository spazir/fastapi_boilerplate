from typing import Self

import pytest

from app.application.ports.question_repository import QuestionRepository
from app.application.ports.unit_of_work import UnitOfWork
from app.application.question.dto import CreateQuestion
from app.application.question.exceptions import QuestionNotFound
from app.application.question.services import QuestionService
from app.domain.question.entities import Question, QuestionStatus


class FakeRepository(QuestionRepository):
    """جایگزین درون‌حافظه‌ای مخزن برای تست سریع منطق کاربردی."""

    def __init__(self):
        self.items: dict[int, Question] = {}
        self.next_id = 1

    async def get(self, question_id):
        return self.items.get(question_id)

    async def add(self, question):
        question.id = self.next_id
        self.next_id += 1
        self.items[question.id] = question
        return question

    async def save(self, question):
        self.items[question.id] = question


class FakeUnitOfWork(UnitOfWork):
    def __init__(self, repository: FakeRepository) -> None:
        self._questions = repository
        self.committed = False

    @property
    def questions(self) -> FakeRepository:
        return self._questions

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False

    async def commit(self):
        self.committed = True


@pytest.fixture
def service():
    uow = FakeUnitOfWork(FakeRepository())
    return QuestionService(lambda: uow), uow


@pytest.mark.asyncio
async def test_service_creates_question_and_commits(service):
    app_service, uow = service
    result = await app_service.create(CreateQuestion("عنوان سؤال", "متن کامل سؤال"))
    assert result.id == 1
    assert uow.questions.items[1].status is QuestionStatus.PENDING
    assert uow.committed


@pytest.mark.asyncio
async def test_service_raises_when_question_does_not_exist(service):
    app_service, _ = service
    with pytest.raises(QuestionNotFound):
        await app_service.approve(999)
