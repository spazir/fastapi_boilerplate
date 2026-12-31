from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.domain.question.entities import QuestionStatus


class CreateQuestionRequest(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    content: str = Field(min_length=5)


class RejectQuestionRequest(BaseModel):
    reason: str = Field(min_length=1, max_length=2000)


class QuestionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    status: QuestionStatus
    rejection_reason: str | None
    created_at: datetime | None
    updated_at: datetime | None
