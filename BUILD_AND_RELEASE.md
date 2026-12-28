# Build & release

1. **Key (once):** `bash scripts/make-keystore.sh keystore` → `keystore/myhealthmaster-release.jks` + `keystore.properties`. Back them up offline. Losing the key means you can never update the app. The key is git-ignored.
2. **APK:** `bash scripts/build-apk.sh` (javac → dx → aapt → zipalign → apksigner v1+v2+v3). Output in `build/out/` with SHA-256 and certificate dump. The script aborts on a debug certificate.
3. **versionCode** = major*10000 + minor*100 + patch from `package.json` (1.0.0 → 10000). Raise it for every release.
4. **Cafe Bazaar / Myket:** upload the APK, paste the texts from `STORE_TEXTS.txt`, upload 1600×900 images and `assets/logo-512.png`.
5. **GitHub Actions:** add secrets `ANDROID_KEYSTORE_BASE64` (`base64 -w0 key.jks`), `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS` (`myhealthmaster`), `ANDROID_KEY_PASSWORD`, then run the workflow. Not executed by the authors.
6. **Gradle / Android Studio:** `settings.gradle` + `android/build.gradle` (AGP 8.7.3, Gradle 8.9, JDK 17). Not executed by the authors; no `gradlew` is included.

The Android shell serves `assets/www` from `https://appassets.androidplatform.net/` through `shouldInterceptRequest`, blocks all other hosts, and declares no permissions.
