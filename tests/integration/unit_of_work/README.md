# تست یکپارچه Unit of Work

سناریوهای ضروری:
- commit موفق باید داده را پس از پایان context قابل مشاهده کند.
- خروج بدون commit باید rollback کند.
- exception داخل context باید rollback کند.
- repositoryهای ساخته‌شده در یک UoW باید از اتصال تراکنشی یکسان استفاده کنند.
