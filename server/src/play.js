// Kontroll av köp i Google Play. Appen skickar köpets token hit. Servern frågar Google om köpet är betalt
// och kvitterar det (acknowledge). Ett köp som inte kvitteras inom tre dagar betalar Google tillbaka.
// Kräver hemligheten PLAY_SERVICE_ACCOUNT: JSON-nyckeln för ett tjänstekonto med åtkomst i Play Console.

export const PACKAGE = 'com.mentor21.app';
// Appar och deras engångsköp. Appen skickar sitt paketnamn i fältet pkg (saknas det gäller 21Mentor).
export const PRODUCTS = { 'com.mentor21.app': new Set(['pro']), 'com.mentor21.yatzy': new Set(['yatzy_pro']) };
export const SKUS = PRODUCTS[PACKAGE];
const SCOPE = 'https://www.googleapis.com/auth/androidpublisher';
const TOKEN_URL = 'https://oauth2.googleapis.com/token';

const b64url = buf => {
  const s = typeof buf === 'string' ? btoa(unescape(encodeURIComponent(buf))) : btoa(String.fromCharCode(...new Uint8Array(buf)));
  return s.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
};

function pemToDer(pem) {
  const b = atob(pem.replace(/-----[^-]+-----/g, '').replace(/\s+/g, ''));
  const u = new Uint8Array(b.length);
  for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
  return u.buffer;
}

export async function signJwt(sa, now = Math.floor(Date.now() / 1000)) {
  const head = b64url(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const body = b64url(JSON.stringify({ iss: sa.client_email, scope: SCOPE, aud: TOKEN_URL, iat: now, exp: now + 3600 }));
  const key = await crypto.subtle.importKey('pkcs8', pemToDer(sa.private_key), { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key, new TextEncoder().encode(head + '.' + body));
  return head + '.' + body + '.' + b64url(sig);
}

let cached = null;
export function resetTokenCache() { cached = null; }

async function accessToken(env, fetchFn) {
  if (cached && cached.exp > Date.now() + 60000) return cached.token;
  const sa = JSON.parse(env.PLAY_SERVICE_ACCOUNT);
  const r = await fetchFn(TOKEN_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: 'grant_type=' + encodeURIComponent('urn:ietf:params:oauth:grant-type:jwt-bearer') + '&assertion=' + (await signJwt(sa)),
  });
  if (!r.ok) throw new Error('token ' + r.status);
  const j = await r.json();
  cached = { token: j.access_token, exp: Date.now() + (j.expires_in || 3600) * 1000 };
  return cached.token;
}

// Svar: {ok:true} = betalt och kvitterat. {ok:false} = inget giltigt köp. Status 503 = försök igen senare.
export async function handleVerify(req, env, cors, fetchFn = fetch) {
  const out = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...cors, 'Content-Type': 'application/json' } });
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return out({ ok: false }, 405);
  if (!env.PLAY_SERVICE_ACCOUNT) return out({ ok: false, e: 'unconfigured' }, 503);
  let b;
  try { b = await req.json(); } catch { return out({ ok: false }, 400); }
  const sku = String((b && b.sku) || ''), token = String((b && b.token) || ''), pkg = String((b && b.pkg) || PACKAGE);
  if (!PRODUCTS[pkg] || !PRODUCTS[pkg].has(sku) || !/^[A-Za-z0-9._\-]{10,1000}$/.test(token)) return out({ ok: false }, 400);
  let at;
  try { at = await accessToken(env, fetchFn); } catch { return out({ ok: false, e: 'auth' }, 503); }
  const url = `https://androidpublisher.googleapis.com/androidpublisher/v3/applications/${pkg}/purchases/products/${sku}/tokens/${token}`;
  const r = await fetchFn(url, { headers: { Authorization: 'Bearer ' + at } });
  if (r.status === 400 || r.status === 404 || r.status === 410) return out({ ok: false });
  if (!r.ok) return out({ ok: false, e: 'google' }, 503);
  const p = await r.json();
  // purchaseState: 0 = betalt, 1 = avbrutet, 2 = väntar på betalning.
  if (p.purchaseState !== 0) return out({ ok: false, pending: p.purchaseState === 2 });
  if (p.acknowledgementState !== 1) {
    const a = await fetchFn(url + ':acknowledge', { method: 'POST', headers: { Authorization: 'Bearer ' + at, 'Content-Type': 'application/json' }, body: '{}' });
    // Köpet är betalt även om kvitteringen misslyckas. Appen frågar igen nästa gång den startar.
    if (!a.ok) return out({ ok: true, acked: false });
  }
  return out({ ok: true });
}
