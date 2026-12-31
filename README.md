# نمونه معماری FastAPI + Tortoise ORM

این مخزن یک نمونه آموزشی برای جداسازی Domain، Application، Infrastructure و
Presentation با محوریت Service Layer است.

قراردادهای Repository و Unit of Work به‌صورت `ABC` در Application تعریف شده‌اند.
جزئیات اتصال لایه‌ها در [راهنمای معماری](ARCHITECTURE.md) آمده است.

## اجرا

```bash
cp .env.example .env
docker compose up --build
```

سپس مستندات API در `/docs` در دسترس است.

## نصب محلی

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

برای اجرای تست‌های واحد:

```bash
pytest tests/unit -q
```

> قبل از اجرای نسخه عملیاتی، migrationها را با Aerich اعمال کنید. در این نمونه
> عمداً `generate_schemas` به‌صورت خودکار فراخوانی نشده است.

## APIهای نمونه

- `POST /api/v1/admin/questions` ایجاد سؤال
- `POST /api/v1/admin/questions/{id}/approve` تأیید سؤال
- `POST /api/v1/admin/questions/{id}/reject` رد سؤال

این نمونه احراز هویت و مجوز مدیر را پیاده‌سازی نمی‌کند؛ در پروژه واقعی باید
Dependency مربوط به نقش/مجوز پیش از ورود به مورد کاربردی اضافه شود.
