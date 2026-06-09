# SymChecker

**Symbol Structure Analyzer**

> Built with the assistance of AI

---

## What is SymCheck?

SymCheck is a lightweight desktop tool for analyzing text and code files. It scans files line by line and detects issues with paired characters — mismatches, unusually high counts, or unexpectedly low counts — and reports them in a clean, sortable table.

## Features

- **Pair detection** — checks `""`, `''`, `()`, `[]`, `{}`
- **Flexible conditions** — find lines where a symbol appears more/less than a threshold
- **Mismatch detection** — flags lines where opening and closing counts differ
- **Line preview** — click any result to see the full line content
- **CSV export** — save results for use in other tools
- **Dark / Light theme** — toggle between themes at any time
- **English / Persian (FA) interface** — full i18n support with locale files
- **Drag & drop** — drop a file directly onto the window to analyze it

## Requirements

- Python 3.10+
- PySide6

```bash
pip install PySide6
```

## Project Structure

```
SymCheck/
├── symcheck.py        # Main application
└── locales/
    ├── en.json        # English strings
    └── fa.json        # Persian strings
```

## Running

```bash
python symcheck.py
```

## Adding a New Language

make an issue or do this :

Create a new file in `locales/` named with the language code (e.g. `de.json`) and copy the keys from `en.json`. The app picks up new locale files automatically on next launch.

## License

MIT

---
---

# SymCheck

**تحلیلگر ساختار نمادها**

> این برنامه با کمک هوش مصنوعی طراحی و توسعه یافته است.

---

## SymCheck چیست؟

SymCheck یک ابزار دسکتاپ سبک برای تحلیل فایل‌های متنی و کد است. فایل را خط به خط اسکن می‌کند و مشکلات مربوط به کاراکترهای جفتی را شناسایی می‌کند — عدم تطابق، تعداد بیش از حد، یا تعداد کمتر از حد انتظار — و نتایج را در یک جدول مرتب نمایش می‌دهد.

## قابلیت‌ها

- **تشخیص جفت کاراکتر** — بررسی `""` و `''` و `()` و `[]` و `{}`
- **شرط انعطاف‌پذیر** — پیدا کردن خطوطی که تعداد یک نماد بیشتر یا کمتر از آستانه تعیین‌شده است
- **تشخیص عدم تطابق** — علامت‌گذاری خطوطی که تعداد باز و بسته با هم برابر نیستند
- **پیش‌نمایش خط** — کلیک روی هر نتیجه محتوای کامل آن خط را نشان می‌دهد
- **خروجی CSV** — ذخیره نتایج برای استفاده در ابزارهای دیگر
- **تم تیره / روشن** — تغییر تم در هر لحظه
- **رابط فارسی / انگلیسی** — پشتیبانی کامل از i18n با فایل‌های locale
- **کشیدن و رها کردن** — فایل را مستقیماً روی پنجره بکشید تا تحلیل شود

## پیش‌نیازها

- Python 3.10 یا بالاتر
- PySide6

```bash
pip install PySide6
```

## ساختار پروژه

```
SymCheck/
├── symcheck.py        # برنامه اصلی
└── locales/
    ├── en.json        # رشته‌های انگلیسی
    └── fa.json        # رشته‌های فارسی
```

## اجرا

```bash
python symcheck.py
```

## افزودن زبان جدید

یک درخواست ثبت کنید یا این کار هارو انجام بدید:

یک فایل جدید در پوشه `locales/` با نام کد زبان بسازید (مثلاً `de.json`) و کلیدها را از `en.json` کپی کنید. برنامه به‌صورت خودکار فایل‌های locale جدید را در اجرای بعدی شناسایی می‌کند.

## لایسنس

MIT
