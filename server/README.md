# 21Mentor spelserver

Server för "Spela med kompis". En Cloudflare Worker med en Durable Object per bord.
Servern blandar skon, delar ut, håller turordningen och räknar ut resultatet. Skon och dealerns dolda kort skickas aldrig till spelarna.
Bordet raderas 30 minuter efter att alla har lämnat det.

- `src/game.js` spelregler (testas med `npm test`)
- `src/worker.js` WebSocket-server: `wss://play.21mentor.com/ws/<KOD>?id=<spelar-id>`
- Laddas upp automatiskt av GitHub Actions när något i `server/` ändras, om hemligheterna `CLOUDFLARE_API_TOKEN` och `CLOUDFLARE_ACCOUNT_ID` finns.

Lokalt: `npm install && npx wrangler dev`, öppna sedan appen från `http://localhost:8080`.
