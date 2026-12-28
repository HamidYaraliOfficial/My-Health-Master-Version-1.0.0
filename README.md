<div align="center">

<img src="assets/logo-512.png" width="120" alt="My Health Master logo">

# My Health Master · مدیر سلامت من

**Your personal health companion — offline, private, bilingual (English LTR / فارسی RTL)**

Created by **Hamid & Hamed Yarali** · حمید یارعلی و حامد یارعلی

![hero](docs/screenshots/store-01-en.png)

</div>

**Language / زبان:** [English](#english) · [فارسی](#فارسی)

---

## English

My Health Master is a utility app (not a game) that helps you organise health information you enter yourself, for you and your family. It runs fully offline: **no account, no ads, no in-app purchases, no permissions, no network access.**

### Features (implemented in v1.0.0)
- **Dashboard** – latest weight, blood pressure, heart rate, glucose, sleep and steps (shows "Not recorded yet" instead of fake numbers), today's doses, next appointment, quick actions, recent activity.
- **Medications** – dose as prescribed, reminder times, Taken/Skip log, history, archive.
- **Records** – documents by category, search/filter (details only; file attachment is not in this version).
- **Lab results** – value, unit and the reference range from *your* report; no automatic normal/abnormal labels without a range.
- **Vitals** – validated manual entry, history, tappable trend charts, BMI as a calculation only.
- **Doctors, appointments, symptom journal, family profiles** (fully separate data per profile).
- **Insights** – charts and summaries built only from recorded data.
- Global search, in-app reminders, PIN lock (salted SHA-256), light/dark, English/Persian with real RTL, text backup/restore, Demo profile (clearly labelled, removable), delete-all.

> This app gives no medical advice or diagnosis. See [KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md) for what is **not** in this version (system notifications, scanner/OCR, attachments, Health Connect, cloud sync, biometrics, encrypted backup).

### Screenshots
Simulated from the real app in a phone-sized Chromium with Demo data (not photos of a physical phone).

<details open><summary>English screens</summary>

![](docs/screenshots/store-02-en.png)
![](docs/screenshots/store-03-en.png)
![](docs/screenshots/store-04-en.png)
![](docs/screenshots/store-05-en.png)
![](docs/screenshots/store-06-en.png)
![](docs/screenshots/store-07-en.png)
</details>

### Build
```bash
# Requirements: JDK 17, aapt, zipalign, apksigner, dalvik-exchange, android.jar (API >= 23)
sudo apt install openjdk-17-jdk-headless aapt zipalign apksigner dalvik-exchange android-sdk-platform-23
bash scripts/make-keystore.sh keystore     # ONCE: creates your private release key (never commit it)
bash scripts/build-apk.sh                  # -> build/out/myhealthmaster-1.0.0-release.apk
python3 tests/e2e.py                       # web tests (pip install playwright; playwright install chromium)
```
The build refuses to run without your own key and fails if the certificate is "Android Debug" or the v2 signature is missing. Alternative: open the project in Android Studio / use `.github/workflows/android.yml` (Gradle files are provided but were **not executed** by the authors; see [BUILD_AND_RELEASE.md](BUILD_AND_RELEASE.md)).

### Structure
`web/` app (HTML/CSS/JS, local fonts) · `android/` WebView shell (Java, manifest, icons) · `scripts/` build + key + logo · `tests/` e2e, screenshots · `docs/screenshots/` store images.

---

## فارسی

«مدیر سلامت من» یک **برنامهٔ کاربردی** (نه بازی) برای مرتب‌کردن اطلاعات سلامتی است که خودتان وارد می‌کنید، برای شما و خانواده. کاملاً آفلاین کار می‌کند: **بدون حساب کاربری، تبلیغ، خرید درون‌برنامه‌ای، مجوز و دسترسی به اینترنت.**

### امکانات (پیاده‌شده در نسخهٔ ۱٫۰٫۰)
- **داشبورد** – آخرین وزن، فشار خون، ضربان قلب، قند خون، خواب و قدم‌ها (به‌جای عدد ساختگی «هنوز ثبت نشده»)، داروهای امروز، نوبت بعدی، دسترسی سریع و فعالیت‌های اخیر.
- **داروها** – دوز طبق نسخه، ساعت‌های مصرف، ثبت «مصرف شد/رد شد»، تاریخچه و بایگانی.
- **پرونده‌ها** – اسناد در دسته‌ها، جستجو و فیلتر (فقط مشخصات؛ پیوست فایل در این نسخه نیست).
- **آزمایش‌ها** – مقدار، واحد و محدودهٔ مرجعِ *برگهٔ خودتان*؛ بدون محدوده، برچسب نرمال/غیرنرمال نمی‌دهد.
- **شاخص‌ها** – ثبت دستی با اعتبارسنجی، تاریخچه، نمودار روند و BMI فقط به‌صورت محاسبه.
- **پزشکان، نوبت‌ها، دفترچهٔ علائم، پروفایل خانواده** (داده‌های کاملاً جدا).
- **تحلیل** – نمودار و خلاصه فقط از روی ثبت‌های شما.
- جستجوی سراسری، یادآوری داخل برنامه، قفل PIN، حالت روشن/تاریک، فارسی (RTL واقعی) و English، پشتیبان‌گیری متنی، پروفایل نمایشی (Demo) و حذف کامل داده‌ها.

> این برنامه توصیه یا تشخیص پزشکی نمی‌دهد. موارد **غیرموجود** در این نسخه (اعلان سیستمی، اسکنر/OCR، پیوست فایل، Health Connect، همگام‌سازی ابری، بیومتریک، پشتیبان رمزنگاری‌شده) در [KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md) آمده است.

### تصاویر
شبیه‌سازی‌شده از خود برنامه با داده‌های Demo (عکس از گوشی واقعی نیست).

<details open><summary>تصاویر فارسی</summary>

![](docs/screenshots/store-01-fa.png)
![](docs/screenshots/store-02-fa.png)
![](docs/screenshots/store-03-fa.png)
![](docs/screenshots/store-04-fa.png)
![](docs/screenshots/store-05-fa.png)
![](docs/screenshots/store-06-fa.png)
![](docs/screenshots/store-07-fa.png)
</details>

### ساخت
دستورها همان بخش Build انگلیسی بالاست. کلید ریلیز را فقط یک‌بار با `scripts/make-keystore.sh` بسازید، آن را هرگز در گیت‌هاب نگذارید و از آن پشتیبان بگیرید؛ برای همهٔ آپدیت‌ها همین کلید لازم است.

---
© Hamid & Hamed Yarali · MIT License for the source code; fonts (Vazirmatn, Inter) are SIL OFL 1.1 (see `web/fonts/LICENSE-*.txt`).
