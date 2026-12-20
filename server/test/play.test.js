import { test, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import { generateKeyPairSync, createVerify } from 'node:crypto';
import { handleVerify, signJwt, resetTokenCache, PACKAGE } from '../src/play.js';

const { privateKey, publicKey } = generateKeyPairSync('rsa', { modulusLength: 2048 });
const SA = { client_email: 'svc@test.iam.gserviceaccount.com', private_key: privateKey.export({ type: 'pkcs8', format: 'pem' }) };
const env = { PLAY_SERVICE_ACCOUNT: JSON.stringify(SA) };
const cors = { 'Access-Control-Allow-Origin': 'https://21mentor.com' };
const TOKEN = 'abcDEF123.token-with_parts';
const post = body => new Request('https://play.21mentor.com/play/verify', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });

// Låtsas-Google: svarar på token-anrop, köpuppslag och kvittering.
function fakeGoogle(purchase, { ackOk = true, lookupStatus = 200 } = {}) {
  const calls = [];
  const fn = async (url, init = {}) => {
    calls.push({ url, method: init.method || 'GET' });
    if (url === 'https://oauth2.googleapis.com/token') return Response.json({ access_token: 'AT', expires_in: 3600 });
    if (url.endsWith(':acknowledge')) return new Response('{}', { status: ackOk ? 200 : 500 });
    if (lookupStatus !== 200) return new Response('{}', { status: lookupStatus });
    return Response.json(purchase);
  };
  fn.calls = calls;
  return fn;
}

beforeEach(() => resetTokenCache());

test('JWT signeras med RS256 och rätt scope', async () => {
  const jwt = await signJwt(SA, 1000);
  const [h, b, s] = jwt.split('.');
  const dec = x => JSON.parse(Buffer.from(x, 'base64url').toString());
  assert.equal(dec(h).alg, 'RS256');
  assert.equal(dec(b).iss, SA.client_email);
  assert.equal(dec(b).scope, 'https://www.googleapis.com/auth/androidpublisher');
  assert.equal(dec(b).exp, 4600);
  const v = createVerify('RSA-SHA256'); v.update(h + '.' + b);
  assert.ok(v.verify(publicKey, Buffer.from(s, 'base64url')));
});

test('betalt köp som inte är kvitterat: godkänns och kvitteras', async () => {
  const g = fakeGoogle({ purchaseState: 0, acknowledgementState: 0 });
  const r = await handleVerify(post({ sku: 'pro', token: TOKEN }), env, cors, g);
  assert.equal(r.status, 200);
  assert.deepEqual(await r.json(), { ok: true });
  const ack = g.calls.find(c => c.url.endsWith(':acknowledge'));
  assert.ok(ack && ack.method === 'POST');
  assert.ok(ack.url.includes(`/applications/${PACKAGE}/purchases/products/pro/tokens/${TOKEN}`));
  assert.equal(r.headers.get('Access-Control-Allow-Origin'), 'https://21mentor.com');
});

test('redan kvitterat köp: godkänns utan ny kvittering', async () => {
  const g = fakeGoogle({ purchaseState: 0, acknowledgementState: 1 });
  const r = await handleVerify(post({ sku: 'pro', token: TOKEN }), env, cors, g);
  assert.deepEqual(await r.json(), { ok: true });
  assert.equal(g.calls.some(c => c.url.endsWith(':acknowledge')), false);
});

test('väntande eller avbrutet köp godkänns inte', async () => {
  let r = await handleVerify(post({ sku: 'pro', token: TOKEN }), env, cors, fakeGoogle({ purchaseState: 2, acknowledgementState: 0 }));
  assert.deepEqual(await r.json(), { ok: false, pending: true });
  r = await handleVerify(post({ sku: 'pro', token: TOKEN }), env, cors, fakeGoogle({ purchaseState: 1 }));
  assert.deepEqual(await r.json(), { ok: false, pending: false });
});

test('okänd token godkänns inte', async () => {
  const r = await handleVerify(post({ sku: 'pro', token: TOKEN }), env, cors, fakeGoogle(null, { lookupStatus: 404 }));
  assert.equal(r.status, 200);
  assert.deepEqual(await r.json(), { ok: false });
});

test('Google nere eller kvittering misslyckas: 503 eller ok utan kvittering', async () => {
  let r = await handleVerify(post({ sku: 'pro', token: TOKEN }), env, cors, fakeGoogle(null, { lookupStatus: 500 }));
  assert.equal(r.status, 503);
  r = await handleVerify(post({ sku: 'pro', token: TOKEN }), env, cors, fakeGoogle({ purchaseState: 0, acknowledgementState: 0 }, { ackOk: false }));
  assert.deepEqual(await r.json(), { ok: true, acked: false });
});

test('felaktiga anrop och saknad nyckel', async () => {
  const g = fakeGoogle({ purchaseState: 0, acknowledgementState: 1 });
  assert.equal((await handleVerify(post({ sku: 'gold', token: TOKEN }), env, cors, g)).status, 400);
  assert.equal((await handleVerify(post({ sku: 'pro', token: 'x/../y' }), env, cors, g)).status, 400);
  assert.equal((await handleVerify(post({ sku: 'pro', token: TOKEN }), {}, cors, g)).status, 503);
  assert.equal((await handleVerify(new Request('https://x/play/verify', { method: 'OPTIONS' }), env, cors, g)).status, 204);
  assert.equal((await handleVerify(new Request('https://x/play/verify'), env, cors, g)).status, 405);
  assert.equal(g.calls.length, 0);
});

test('Yatzy Mentor: eget paketnamn och egen produkt', async () => {
  const g = fakeGoogle({ purchaseState: 0, acknowledgementState: 0 });
  const r = await handleVerify(post({ pkg: 'com.mentor21.yatzy', sku: 'yatzy_pro', token: TOKEN }), env, cors, g);
  assert.deepEqual(await r.json(), { ok: true });
  assert.ok(g.calls.some(c => c.url.includes(`/applications/com.mentor21.yatzy/purchases/products/yatzy_pro/tokens/${TOKEN}`)));
  const wrongSku = await handleVerify(post({ pkg: 'com.mentor21.yatzy', sku: 'pro', token: TOKEN }), env, cors, g);
  assert.equal(wrongSku.status, 400);
  const unknown = await handleVerify(post({ pkg: 'com.evil.app', sku: 'pro', token: TOKEN }), env, cors, g);
  assert.equal(unknown.status, 400);
});
