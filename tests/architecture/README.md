# تست‌های معماری

قواعد پیشنهادی برای افزودن تست:
- domain نباید FastAPI یا Tortoise را import کند.
- application نباید infrastructure یا presentation را import کند.
- infrastructure می‌تواند domain و application ports را پیاده‌سازی کند.
- presentation فقط از application و DTOهای ورودی/خروجی استفاده کند.
