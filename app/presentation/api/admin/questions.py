from fastapi import APIRouter, Depends, status

from app.application.question.dto import CreateQuestion
from app.application.question.services import QuestionService
from app.dependencies.question import get_question_service
from app.presentation.api.schemas.question import (
    CreateQuestionRequest,
    QuestionResponse,
    RejectQuestionRequest,
)

router = APIRouter(prefix="/admin/questions", tags=["مدیریت سؤالات"])


@router.post("", response_model=QuestionResponse, status_code=status.HTTP_201_CREATED)
async def create_question(
    payload: CreateQuestionRequest,
    service: QuestionService = Depends(get_question_service),
):
    """Endpoint فقط ورودی HTTP را به فرمان کاربردی تبدیل می‌کند."""
    result = await service.create(CreateQuestion(title=payload.title, content=payload.content))
    return QuestionResponse(**result.__dict__)


@router.post("/{question_id}/approve", response_model=QuestionResponse)
async def approve_question(
    question_id: int,
    service: QuestionService = Depends(get_question_service),
):
    result = await service.approve(question_id)
    return QuestionResponse(**result.__dict__)


@router.post("/{question_id}/reject", response_model=QuestionResponse)
async def reject_question(
    question_id: int,
    payload: RejectQuestionRequest,
    service: QuestionService = Depends(get_question_service),
):
    result = await service.reject(question_id, payload.reason)
    return QuestionResponse(**result.__dict__)
