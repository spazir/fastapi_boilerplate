import pytest

from app.application.question.dto import CreateQuestion
from app.application.question.services import QuestionService
from app.domain.question.entities import Question, QuestionStatus
from app.domain.shared.exceptions import QuestionNotFound


class FakeRepository:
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


class FakeUnitOfWork:
    def __init__(self, repository):
        self.questions = repository
        self.committed = False

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False

    async def commit(self):
        self.committed = True


@pytest.fixture
def service():
    repository = FakeRepository()
    return QuestionService(lambda: FakeUnitOfWork(repository)), repository


@pytest.mark.asyncio
async def test_service_creates_question_and_commits(service):
    app_service, repository = service
    result = await app_service.create(CreateQuestion("عنوان سؤال", "متن کامل سؤال"))
    assert result.id == 1
    assert repository.items[1].status is QuestionStatus.PENDING


@pytest.mark.asyncio
async def test_service_raises_when_question_does_not_exist(service):
    app_service, _ = service
    with pytest.raises(QuestionNotFound):
        await app_service.approve(999)
