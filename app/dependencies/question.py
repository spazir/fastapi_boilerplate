from app.application.question.services import QuestionService
from app.infrastructure.unit_of_work.tortoise import TortoiseUnitOfWork


def get_question_service() -> QuestionService:
    """
    Composition Root ساده: وابستگی‌های concrete در مرز برنامه ساخته می‌شوند.
    در تست می‌توان همین وابستگی را با FakeUnitOfWork جایگزین کرد.
    """
    return QuestionService(uow_factory=TortoiseUnitOfWork)
