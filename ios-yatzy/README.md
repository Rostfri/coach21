# Yatzy Mentor för iPhone

Samma uppbyggnad som 21Mentors iPhone-app (se `../ios/README.md`), men visar Yatzy-webbappen i `../yatzy/`
(index.html, i18n.js och strategitabellerna yatzy_ev.bin.gz, yatzy_us_ev.bin.gz och yatzy_de_ev.bin.gz kopieras in vid varje bygge).

- **Paket-id:** `com.mentor21.yatzy`, **produkt-id för Pro:** `yatzy_pro` (engångsköp, Non-Consumable)
- Byggs och laddas upp till TestFlight av GitHub Actions: `.github/workflows/ios-yatzy.yml`
- Testköp i simulatorn: välj `Products.storekit` under *Edit Scheme › Run › Options › StoreKit Configuration*.
