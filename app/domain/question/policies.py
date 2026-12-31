from app.domain.question.entities import Question, QuestionStatus


def can_be_reviewed(question: Question) -> bool:
    """سیاست دامنه‌ای قابل استفاده در چند مورد کاربردی."""
    return question.status is QuestionStatus.PENDING
