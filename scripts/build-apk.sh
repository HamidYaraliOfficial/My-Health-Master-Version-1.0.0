#!/usr/bin/env bash
# Offline-capable build without Gradle: javac -> dx -> aapt -> zipalign -> apksigner (v1+v2+v3).
# Needs: JDK 11+, aapt, zipalign, apksigner, dalvik-exchange (dx), android.jar (any API >= 23).
#   Ubuntu/Debian: sudo apt install openjdk-17-jdk-headless aapt zipalign apksigner dalvik-exchange android-sdk-platform-23
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
KS_DIR="${KS_DIR:-$ROOT/keystore}"; PROPS="$KS_DIR/keystore.properties"
[ -f "$PROPS" ] || { echo "ERROR: $PROPS missing. Run scripts/make-keystore.sh first. (Debug-signed builds are rejected by Cafe Bazaar.)"; exit 1; }
get(){ grep "^$1=" "$PROPS" | cut -d= -f2-; }
JKS="$KS_DIR/$(get storeFile)"; ALIAS="$(get keyAlias)"; SP="$(get storePassword)"; KP="$(get keyPassword)"
ANDROID_JAR="${ANDROID_JAR:-$(ls /usr/lib/android-sdk/platforms/*/android.jar 2>/dev/null | head -1)}"
VER="$(python3 -c 'import json;print(json.load(open("package.json"))["version"])')"
IFS=. read -r MA MI PA <<<"$VER"; VCODE=$((MA*10000+MI*100+PA))
B="$ROOT/build"; rm -rf "$B"; mkdir -p "$B/classes" "$B/assets" "$B/out"
python3 scripts/make_logo.py "$ROOT/assets" "$ROOT/android/res" >/dev/null
cp -r web "$B/assets/www"; rm -f "$B/assets/www/fonts/LICENSE-"*.txt; mkdir -p "$B/assets/www/fonts"; cp web/fonts/LICENSE-*.txt "$B/assets/www/fonts/"
javac -nowarn -source 8 -target 8 -bootclasspath "$ANDROID_JAR" -d "$B/classes" android/java/com/hamidyarali/myhealthmaster/*.java 2>/dev/null || { echo "javac failed"; javac -source 8 -target 8 -bootclasspath "$ANDROID_JAR" -d "$B/classes" android/java/com/hamidyarali/myhealthmaster/*.java; exit 1; }
(cd "$B" && dalvik-exchange --dex --output=classes.dex classes >/dev/null)
aapt package -f -M android/AndroidManifest.xml -S android/res -A "$B/assets" -I "$ANDROID_JAR" \
  --min-sdk-version 24 --target-sdk-version 34 --version-code "$VCODE" --version-name "$VER" -F "$B/unsigned.apk"
(cd "$B" && aapt add unsigned.apk classes.dex >/dev/null)
zipalign -f -p 4 "$B/unsigned.apk" "$B/aligned.apk"
OUT="$B/out/myhealthmaster-$VER-release.apk"
apksigner sign --ks "$JKS" --ks-key-alias "$ALIAS" --ks-pass "pass:$SP" --key-pass "pass:$KP" \
  --min-sdk-version 23 --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true --out "$OUT" "$B/aligned.apk"
CERT="$(apksigner verify --verbose --min-sdk-version 23 --print-certs "$OUT")"; echo "$CERT" > "$B/out/CERTIFICATE.txt"
echo "$CERT" | grep -qi "Android Debug" && { echo "FAIL: debug certificate detected"; rm -f "$OUT"; exit 1; }
echo "$CERT" | grep -q "v1 scheme (JAR signing): true" || { echo "FAIL: v1 signature missing"; exit 1; }
echo "$CERT" | grep -q "v2 scheme (APK Signature Scheme v2): true" || { echo "FAIL: v2 signature missing"; exit 1; }
(cd "$B/out" && sha256sum "$(basename "$OUT")" > "$(basename "$OUT").sha256")
echo "OK: $OUT (versionName $VER, versionCode $VCODE)"
