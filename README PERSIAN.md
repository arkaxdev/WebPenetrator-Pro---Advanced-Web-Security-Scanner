# WebPenetrator Pro - Advanced Web Security Scanner
## ابزار حرفه‌ای تست نفوذ وب با رابط گرافیکی

![WebPenetrator Pro](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![License](https://img.shields.io/badge/license-Research-red.svg)

WebPenetrator Pro یک ابزار تست نفوذ وب پیشرفته با رابط گرافیکی کاربرپسند است که برای شناسایی آسیب‌پذیری‌های امنیتی در وب‌سایت‌ها طراحی شده است.

## 🚀 ویژگی‌ها

### اسکنرهای آسیب‌پذیری
- **XSS Scanner**: شناسایی آسیب‌پذیری‌های Cross-Site Scripting (Reflected, Stored, DOM-based)
- **SQL Injection Scanner**: تست انواع SQL Injection (Error-based, Blind, Time-based)
- **CSRF Scanner**: شناسایی آسیب‌پذیری‌های Cross-Site Request Forgery
- **LFI/RFI Scanner**: تست Local/Remote File Inclusion
- **SSRF Scanner**: شناسایی Server-Side Request Forgery
- **XXE Scanner**: تست XML External Entity Injection
- **Command Injection Scanner**: شناسایی آسیب‌پذیری‌های Command Injection
- **File Upload Scanner**: تست آسیب‌پذیری‌های آپلود فایل
- **Authentication Scanner**: تست مکانیزم‌های احراز هویت
- **CORS Scanner**: بررسی تنظیمات CORS
- **Security Headers Scanner**: بررسی هدرهای امنیتی

### ابزارهای اضافی
- **Web Crawler**: کرال خودکار وب‌سایت
- **Port Scanner**: اسکن پورت‌های باز
- **Subdomain Scanner**: شناسایی زیردامنه‌ها
- **Fuzzer**: تست با ورودی‌های تصادفی
- **Encoder/Decoder**: رمزگذاری و رمزگشایی

### رابط گرافیکی
- طراحی مدرن با PyQt5
- تم تاریک حرفه‌ای
- داشبورد تعاملی
- نمایش real-time نتایج
- نمودارهای آماری

### گزارش‌دهی
- گزارش HTML با طراحی حرفه‌ای
- خروجی PDF
- Export به JSON و CSV
- نمودارهای آماری
- توصیه‌های رفع آسیب‌پذیری

## 📋 پیش‌نیازها

- Python 3.8 یا بالاتر
- Windows/Linux/macOS
- wkhtmltopdf (برای تولید PDF)

## 🔧 نصب

### 1. کلون کردن پروژه
```bash
git clone https://github.com/arkaxdev/WebPenetrator-Pro---Advanced-Web-Security-Scanner.git
cd webpenetrator-pro
```

### 2. ایجاد محیط مجازی
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 3. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

### 4. نصب wkhtmltopdf (برای گزارش PDF)
- **Windows**: دانلود از [wkhtmltopdf.org](https://wkhtmltopdf.org/downloads.html)
- **Linux**: `sudo apt-get install wkhtmltopdf`
- **macOS**: `brew install wkhtmltopdf`

## 🚀 اجرا

```bash
python main.py
```

## 📖 راهنمای استفاده

### 1. شروع اسکن
1. URL هدف را وارد کنید
2. پروفایل اسکن را انتخاب کنید:
   - **Quick Scan**: اسکن سریع (XSS, SQLi, Headers)
   - **Full Scan**: اسکن کامل (همه ماژول‌ها)
   - **Custom Scan**: انتخاب دستی ماژول‌ها

3. تنظیمات اختیاری:
   - Follow Redirects
   - Include Subdomains
   - Use Proxy
   - Aggressive Mode
   - تعداد Thread

4. دکمه "Start Scan" را کلیک کنید

### 2. مشاهده نتایج
- **Dashboard**: نمای کلی از آسیب‌پذیری‌ها
- **Scan Results**: جزئیات کامل هر آسیب‌پذیری
- **Analytics**: نمودارهای آماری
- **Logs**: لاگ‌های دقیق اسکن

### 3. تولید گزارش
1. منوی File > Export Report
2. انتخاب فرمت (PDF, HTML, JSON, CSV)
3. انتخاب گزینه‌های گزارش
4. ذخیره فایل

## ⚙️ تنظیمات پیشرفته

### استفاده از Proxy
```python
# در تنظیمات، Proxy را فعال کنید
# آدرس proxy را وارد کنید: http://127.0.0.1:8080
```

### سفارشی‌سازی Payloads
فایل‌های ماژول‌ها در `modules/` را ویرایش کنید:
```python
# modules/xss_scanner.py
self.payloads = [
    # اضافه کردن payload جدید
    '<script>alert(document.domain)</script>',
    # ...
]
```

## 🔒 ملاحظات امنیتی

⚠️ **هشدار**: این ابزار فقط برای تست امنیتی سیستم‌های مجاز استفاده شود!

- همیشه مجوز کتبی برای تست داشته باشید
- از این ابزار علیه سیستم‌های غیرمجاز استفاده نکنید
- مسئولیت استفاده نادرست بر عهده کاربر است

## 🐛 رفع مشکلات

### خطای Import ماژول‌ها
```bash
pip install --upgrade -r requirements.txt
```

### خطای تولید PDF
- مطمئن شوید wkhtmltopdf نصب شده است
- مسیر wkhtmltopdf را به PATH اضافه کنید

### مشکل در اجرای GUI
```bash
# نصب مجدد PyQt5
pip uninstall PyQt5 PyQt5-Qt5 PyQt5-sip
pip install PyQt5
```

## 📊 ساختار پروژه

```
webpenetrator-pro/
├── main.py                 # نقطه ورود اصلی
├── requirements.txt        # وابستگی‌ها
├── README.md              # مستندات
├── core/                  # هسته اصلی
│   ├── scanner_engine.py  # موتور اسکن
│   └── report_generator.py # تولید گزارش
├── gui/                   # رابط گرافیکی
│   ├── main_window.py     # پنجره اصلی
│   ├── dashboard_widget.py # داشبورد
│   └── ...
├── modules/               # ماژول‌های اسکنر
│   ├── xss_scanner.py
│   ├── sqli_scanner.py
│   └── ...
└── assets/               # تصاویر و آیکون‌ها
```

## 🤝 مشارکت

مشارکت‌های شما در بهبود این پروژه بسیار ارزشمند است:

1. Fork کنید
2. Branch جدید ایجاد کنید (`git checkout -b feature/amazing-feature`)
3. تغییرات را Commit کنید (`git commit -m 'Add amazing feature'`)
4. Push کنید (`git push origin feature/amazing-feature`)
5. Pull Request ایجاد کنید

## 📝 لایسنس

این پروژه برای اهداف تحقیقاتی و آموزشی توسعه داده شده است.

## 👥 تیم توسعه

- **Lead Developer**: CyberSec Research Lab
- **Security Researchers**: Anonymous Contributors

## 📞 تماس

- Email: security@example.com
- Telegram: @websecuritylab

---

**توجه**: استفاده از این ابزار برای تست سیستم‌های بدون مجوز غیرقانونی است و ممکن است پیگرد قانونی داشته باشد.
