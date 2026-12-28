#!/usr/bin/env bash
# Creates a NEW release key for this app only (JKS, RSA 4096, 30+ years). Never reuse another app's key or the debug key.
set -euo pipefail
OUT="${1:-keystore}"; mkdir -p "$OUT"
[ -e "$OUT/myhealthmaster-release.jks" ] && { echo "Key already exists in $OUT - refusing to overwrite."; exit 1; }
PASS="$(python3 -c 'import secrets,string;a=string.ascii_letters+string.digits;print("".join(secrets.choice(a) for _ in range(24)))')"
keytool -genkeypair -keystore "$OUT/myhealthmaster-release.jks" -storetype JKS -alias myhealthmaster \
  -keyalg RSA -keysize 4096 -validity 10950 -storepass "$PASS" -keypass "$PASS" \
  -dname "CN=Hamid Yarali, OU=MyHealthMaster, O=Hamid Yarali, C=IR"
cat > "$OUT/keystore.properties" <<P
storeFile=myhealthmaster-release.jks
storePassword=$PASS
keyAlias=myhealthmaster
keyPassword=$PASS
P
echo "Created $OUT/myhealthmaster-release.jks and keystore.properties (keep both secret and backed up)."
