import pytest

from app.domain.question.entities import Question, QuestionStatus
from app.domain.question.exceptions import EmptyRejectionReason, InvalidQuestionTransition


def make_question():
    return Question(id=1, title="عنوان معتبر", content="متن سؤال")


def test_approve_changes_pending_question_to_approved():
    question = make_question()
    question.approve()
    assert question.status is QuestionStatus.APPROVED


def test_reject_requires_non_empty_reason():
    question = make_question()
    with pytest.raises(EmptyRejectionReason):
        question.reject("   ")


def test_approved_question_cannot_be_rejected():
    question = make_question()
    question.approve()
    with pytest.raises(InvalidQuestionTransition):
        question.reject("دلیل")
