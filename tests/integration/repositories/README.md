# تست یکپارچه مخزن

برای تست یکپارچه، یک PostgreSQL مجزا برای تست بسازید و در هر تست schema را
با migration آماده کنید. تست repository باید Query واقعی را اجرا کند و
FakeRepository جایگزین این دسته تست‌ها نیست.
