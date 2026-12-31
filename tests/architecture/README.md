# تست‌های معماری

قواعد پیشنهادی برای افزودن تست:
- domain نباید FastAPI یا Tortoise را import کند.
- application نباید infrastructure یا presentation را import کند.
- infrastructure قراردادهای انتزاعی Application را پیاده‌سازی کند و مدل‌های Domain را نگاشت کند.
- presentation سرویس‌ها، DTOها و خطاهای Application و انواع لازم Domain را استفاده کند.
- app/dependencies پیاده‌سازی زیرساخت را به سرویس تزریق کند.
