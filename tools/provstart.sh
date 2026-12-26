#!/usr/bin/env bash
set -eo pipefail
# Stoppar uppladdningen om appen kraschar vid start. APP_DIR och APP väljer app, annars Yatzy Mentor.
APP_DIR="${APP_DIR:-ios-yatzy}"
NAME="${APP:-YatzyMentor}"
xcodebuild build \
  -project "$APP_DIR/$NAME.xcodeproj" \
  -scheme "$NAME" \
  -configuration Release \
  -destination 'generic/platform=iOS Simulator' \
  -derivedDataPath "$HOME/sim" \
  ARCHS=arm64 CODE_SIGNING_ALLOWED=NO | tail -5
APP="$HOME/sim/Build/Products/Release-iphonesimulator/$NAME.app"
ID=$(/usr/libexec/PlistBuddy -c 'Print CFBundleIdentifier' "$APP/Info.plist")
DEV=$(xcrun simctl list devices available -j | python3 -c "
import json, re, sys
d = json.load(sys.stdin)['devices']
r = [(tuple(map(int, re.findall(r'[0-9]+', k.split('iOS')[-1]))), x['udid'], x['name']) for k, v in d.items() if 'iOS' in k for x in v if re.match(r'iPhone [0-9]+', x['name'])]
top = max(a[0] for a in r)
b = [a for a in r if a[0] == top][0]
print(b, file=sys.stderr); print(b[1])")
xcrun simctl bootstatus "$DEV" -b
xcrun simctl install "$DEV" "$APP"
PID=$(xcrun simctl launch "$DEV" "$ID" | awk '{print $NF}')
sleep 25
if [ "$1" = "visa" ]; then sleep 60; fi
xcrun simctl io "$DEV" screenshot "$CM_BUILD_DIR/provstart.png" || echo "Skärmbilden misslyckades"
if ! ps -p "$PID" >/dev/null; then
  echo "Appen kraschade vid start"
  cat "$HOME"/Library/Logs/DiagnosticReports/"$NAME"* 2>/dev/null | head -80 || true
  exit 1
fi
echo "Appen startar och är igång"
xcrun simctl shutdown "$DEV"
if [ "$1" = "visa" ]; then
  # Liten bild i loggen, så att den kan läsas utan nedladdning
  sips -Z 900 -s format jpeg -s formatOptions 45 "$CM_BUILD_DIR/provstart.png" --out "$HOME/liten.jpg" >/dev/null
  echo "BILD-START"; base64 -i "$HOME/liten.jpg" | tr -d '\n'; echo; echo "BILD-SLUT"
fi
