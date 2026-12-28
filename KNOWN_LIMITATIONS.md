# Known limitations / محدودیت‌های شناخته‌شده

Honest status of v1.0.0. / وضعیت صادقانهٔ نسخهٔ ۱٫۰٫۰.

| Area / بخش | Status / وضعیت |
|---|---|
| Dashboard, vitals + charts, medications + dose log, records (metadata), lab results with user-entered reference range, doctors, appointments, symptoms, family profiles, insights, search, reminders list, PIN lock, backup/restore (text), demo profile, delete-all | **Implemented and tested** in Chromium (`tests/e2e.py`, 29 checks). Needs device verification on a real phone. |
| Android WebView shell, signing, APK | Built and signature-verified. **Not run on a real phone or emulator** in the delivery environment. |
| System notifications / alarms for medication | **Not implemented.** Reminders are shown inside the app only. |
| Document scanner (camera), OCR, file/PDF/image attachments, medical image viewer / DICOM | **Not implemented.** Records store details only. |
| Health Connect, cloud sync, online account, AI assistant | **Not implemented / requires external service.** |
| Biometric lock | **Not implemented.** PIN only; it locks the UI and does not encrypt stored data (data lives in the app's private WebView storage). |
| Encrypted backup | **Not implemented.** Backup is plain text. |
| PDF/CSV export, Emergency Card, Sleep/Nutrition/Habit journals, imperial units, Jalali calendar | **Not implemented** (dates are shown in the Gregorian calendar, digits localised). |
| Tests | Web e2e only. No Kotlin/Compose unit tests: the app is a WebView app, not Kotlin/Compose as in the long spec. |
| Gradle / GitHub Actions | Files provided but **not executed** (Google/Maven are blocked in the delivery environment). The shell-script build was executed. |
| Old WebView (< Chrome 64) | Code avoids modern syntax and `boot.js` shows a diagnostics screen on failure; not tested on old engines. `android:configChanges` omits `density` (API 24 attribute unavailable to the build android.jar). |
