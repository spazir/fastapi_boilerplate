class ApplicationError(Exception):
    """ریشه خطاهایی که در مرز لایه کاربردی قابل ترجمه به پاسخ API هستند."""


class QuestionNotFound(ApplicationError):
    """سؤال موردنظر در مخزن پیدا نشده است."""


class DuplicateQuestion(ApplicationError):
    """شناسه سؤال تکراری است."""
