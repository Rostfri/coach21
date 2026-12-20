# 21Mentor för iPhone

Xcode-projekt som visar webbappen (`../index.html`) i en WKWebView och säljer Pro via App Store (StoreKit 2).

- **Paket-id:** `com.mentor21.app`, **produkt-id för Pro:** `pro` (engångsköp, Non-Consumable)
- **Minsta iOS:** 15.0, bara iPhone och stående läge
- Webbappen kopieras in i appen vid varje bygge (byggsteget *Kopiera webbappen*), så appen fungerar utan nät.
  Ändringar i `index.html` kommer med nästa gång appen byggs och skickas in.
- Sidan visas från `mentor21://app/`. Spelservern godkänner det ursprunget (se `server/src/worker.js`).
- Guider och integritetspolicy öppnas från 21mentor.com i ett Safari-fönster inne i appen.

## Filer

| Fil | Vad den gör |
|---|---|
| `Mentor21/AppDelegate.swift` | Startar appen |
| `Mentor21/WebViewController.swift` | Webbvyn, länkar, dela-meny och meddelanden till/från sidan |
| `Mentor21/Store.swift` | Köp, återställning och kontroll av köp (StoreKit 2) |
| `Products.storekit` | Låtsasbutik för att testa köp i simulatorn |

## Meddelanden mellan sidan och appen

Sidan skickar `window.webkit.messageHandlers.c21.postMessage({cmd})`, där `cmd` är `init`, `buy`, `restore` eller `share`.
Appen svarar genom att anropa `c21Native.price(pris)`, `c21Native.owned()`, `c21Native.failed('cancel'|'pending'|'error')`
eller `c21Native.restored(true|false)`.

## Bygga och testa på Macen

1. Öppna `ios/Mentor21.xcodeproj` i Xcode.
2. Välj projektet **Mentor21** i vänsterspalten, fliken **Signing & Capabilities**, och välj ditt team under **Team**.
3. Testköp i simulatorn: **Product › Scheme › Edit Scheme… › Run › Options › StoreKit Configuration** → välj `Products.storekit`.
4. Välj en iPhone-simulator högst upp och tryck **Run** (▶).

## Skicka in till App Store

1. App Store Connect: skapa appen (paket-id `com.mentor21.app`) och engångsköpet `pro` under **Monetization › In-App Purchases**.
2. Xcode: välj **Any iOS Device (arm64)**, sedan **Product › Archive**.
3. I fönstret som öppnas: **Distribute App › App Store Connect › Upload**.
4. App Store Connect: välj bygget, lägg till engångsköpet i versionen och skicka in.

Höj `CURRENT_PROJECT_VERSION` (byggnummer) inför varje ny uppladdning, och `MARKETING_VERSION` vid en ny version.
