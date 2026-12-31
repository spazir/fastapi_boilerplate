from tortoise import fields
from tortoise.models import Model


class QuestionRecord(Model):
    """
    مدل نگاشت رابطه‌ای (ORM Model).

    این کلاس شکل ذخیره‌سازی داده را توصیف می‌کند؛ قواعد تأیید و رد سؤال
    در اینجا قرار نمی‌گیرند و در مدل دامنه نگهداری می‌شوند.
    """

    id = fields.IntField(primary_key=True)
    title = fields.CharField(max_length=200)
    content = fields.TextField()
    status = fields.CharField(max_length=20, default="pending", index=True)
    rejection_reason = fields.TextField(null=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta:
        table = "questions"
