class QuestionDomainError(Exception):
    """ریشه خطاهای مربوط به قواعد دامنه سؤال."""


class InvalidQuestionTransition(QuestionDomainError):
    """زمانی رخ می‌دهد که تغییر وضعیت سؤال با چرخه‌عمر آن سازگار نباشد."""


class EmptyRejectionReason(QuestionDomainError):
    """دلیل رد سؤال نباید خالی باشد."""
