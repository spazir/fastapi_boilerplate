from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.application.question.exceptions import QuestionNotFound
from app.domain.question.exceptions import QuestionDomainError


def register_exception_handlers(app: FastAPI) -> None:
    """ترجمه خطاهای لایه‌های پایین به پاسخ HTTP فقط در لایه Presentation."""

    @app.exception_handler(QuestionNotFound)
    async def question_not_found_handler(request: Request, exc: QuestionNotFound) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(QuestionDomainError)
    async def domain_error_handler(request: Request, exc: QuestionDomainError) -> JSONResponse:
        return JSONResponse(status_code=409, content={"detail": str(exc)})
