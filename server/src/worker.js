// 21Mentor spelserver: en Durable Object per bord. Bordet finns bara medan någon spelar och raderas sedan.
import { DurableObject } from 'cloudflare:workers';
import { Game, newTable } from './game.js';
import { handleVerify } from './play.js';

// mentor21://app är iPhone-appen (sidan visas från appens egna filer).
const ORIGINS = /^https:\/\/(21mentor\.com|www\.21mentor\.com|rostfri\.github\.io)$|^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$|^mentor21:\/\/app$/;
const IDLE_MS = 30 * 60 * 1000;

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === '/play/verify') {
      const origin = req.headers.get('Origin') || '';
      const cors = { 'Access-Control-Allow-Origin': ORIGINS.test(origin) ? origin : 'https://21mentor.com', 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', Vary: 'Origin' };
      return handleVerify(req, env, cors);
    }
    const m = url.pathname.match(/^\/ws\/([A-Z2-9]{4})$/);
    if (!m) return new Response('21Mentor play server', { status: url.pathname === '/' ? 200 : 404 });
    if (req.headers.get('Upgrade') !== 'websocket') return new Response('Expected WebSocket', { status: 426 });
    const origin = req.headers.get('Origin') || '';
    if (origin && !ORIGINS.test(origin)) return new Response('Forbidden', { status: 403 });
    const stub = env.TABLE.get(env.TABLE.idFromName(m[1]));
    return stub.fetch(req);
  },
};

export class Table extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('{"t":"ping"}', '{"t":"pong"}'));
    ctx.blockConcurrencyWhile(async () => { this.state = (await ctx.storage.get('s')) || null; });
  }

  game() { return new Game(this.state, () => crypto.getRandomValues(new Uint32Array(1))[0] / 2 ** 32); }

  async fetch(req) {
    const url = new URL(req.url), q = url.searchParams;
    const id = q.get('id') || '', code = url.pathname.slice(4);
    const pair = new WebSocketPair(), [client, server] = Object.values(pair);
    this.ctx.acceptWebSocket(server);
    const fail = e => { server.send(JSON.stringify({ t: 'error', e })); server.close(4000, e); return new Response(null, { status: 101, webSocket: client }); };
    if (!/^[A-Za-z0-9]{16,40}$/.test(id)) return fail('badid');
    const live = this.state && this.state.seats.some(p => p && p.online);
    if (q.get('create') === '1') {
      if (live) return fail('exists');
      this.state = newTable(code, { decks: q.get('decks'), h17: q.get('h17') === '1', surr: q.get('surr') === '1' });
      this.state.host = id;
      this.state.hostSub = q.get('sub') === '1';
      if (!this.state.hostSub) this.state.hostWeek = await this.usage('hostw:' + id).get('week');
      this.state.hostUsed = await this.usage('host:' + id).get('month');
    } else if (!this.state) return fail('notfound');
    if (this.env.GUEST_MIN) this.state.limit = +this.env.GUEST_MIN * 60000;
    if (this.env.HOST_MIN) this.state.hostCap = +this.env.HOST_MIN * 60000;
    if (this.env.WEEK_MIN) this.state.weekCap = +this.env.WEEK_MIN * 60000;
    const g = this.game(), seat = g.join(id);
    if (seat < 0) return fail('full');
    const p = this.state.seats[seat];
    p.guest = q.get('pro') !== '1';
    if (p.guest) g.setUsed(p, await this.usage(id).get());
    server.serializeAttachment({ id });
    await this.commit();
    return new Response(null, { status: 101, webSocket: client });
  }

  async webSocketMessage(ws, msg) {
    if (!this.state || typeof msg !== 'string' || msg.length > 200) return;
    let m; try { m = JSON.parse(msg); } catch { return; }
    const { id } = ws.deserializeAttachment() || {}, g = this.game();
    const round = this.state.round;
    if (m.t === 'ready') {
      if (this.state.host && !this.state.hostSub && g.weekOut()) this.state.hostWeek = await this.usage('hostw:' + this.state.host).get('week');
      const p = this.state.seats[g.seatOf(id)];
      if (p && p.guest) {
        if (this.state.host) this.state.hostUsed = await this.usage('host:' + this.state.host).get('month');
        g.setUsed(p, await this.usage(id).get());
      }
      if (p && p.blocked) { ws.send('{"t":"error","e":"limit"}'); await this.commit(); return; }
      g.ready(id);
    }
    else if (m.t === 'act') g.act(id, String(m.a));
    else if (m.t === 'leave') { g.drop(id, true); ws.close(1000, 'left'); }
    else if (m.t === 'ping') { ws.send('{"t":"pong"}'); return; }
    if (this.state && this.state.round !== round)
    {
      const td = g.tickTable();
      if (td && this.state.host && !this.state.hostSub) this.state.hostWeek = await this.usage('hostw:' + this.state.host).add(td, 'week');
      let sum = 0;
      for (const [p, d] of g.tickGuests()) { sum += d; g.setUsed(p, await this.usage(p.id).add(d)); }
      if (sum && this.state.host) g.setHostUsed(await this.usage('host:' + this.state.host).add(sum, 'month'));
    }
    await this.commit();
  }

  usage(id) { return this.env.USAGE.get(this.env.USAGE.idFromName(id)); }

  async webSocketClose(ws) { await this.gone(ws); }
  async webSocketError(ws) { await this.gone(ws); }
  async gone(ws) {
    if (!this.state) return;
    const { id } = ws.deserializeAttachment() || {};
    const still = this.ctx.getWebSockets().some(w => w !== ws && (w.deserializeAttachment() || {}).id === id);
    if (!still) this.game().drop(id);
    await this.commit();
  }

  async alarm() {
    if (!this.state) return;
    const g = this.game();
    if (!this.ctx.getWebSockets().length && Date.now() - (this.state.touched || 0) >= IDLE_MS) {
      this.state = null; await this.ctx.storage.deleteAll(); return;
    }
    g.timeout();
    await this.commit();
  }

  async commit() {
    const s = this.state; if (!s) return;
    s.touched = Date.now();
    await this.ctx.storage.put('s', s);
    await this.ctx.storage.setAlarm(s.phase === 'playing' && s.deadline ? s.deadline + 50 : Date.now() + IDLE_MS);
    const g = this.game();
    for (const ws of this.ctx.getWebSockets()) {
      const { id } = ws.deserializeAttachment() || {};
      try { ws.send(JSON.stringify(g.view(id))); } catch {}
    }
  }
}

// Gratistid: per gäst och dygn, och per Pro-värd och månad. Raderas 2 resp. 40 dygn efter senaste användning.
export class Usage extends DurableObject {
  // period 'day' (gäst), 'week' (värdens bordstid, måndag–söndag) eller 'month' (värdens gästpott), räknat i UTC.
  key(period) { return period === 'week' ? 'w' + Math.floor((Date.now() / 86400000 + 3) / 7) : new Date().toISOString().slice(0, period === 'month' ? 7 : 10); }
  async get(period = 'day') { const u = await this.ctx.storage.get('u'); return u && u.day === this.key(period) ? u.ms : 0; }
  async add(ms, period = 'day') {
    const day = this.key(period), u = (await this.ctx.storage.get('u')) || {};
    const next = { day, ms: (u.day === day ? u.ms : 0) + Math.max(0, Math.min(ms, 4 * 5 * 60 * 1000)) };
    await this.ctx.storage.put('u', next);
    await this.ctx.storage.setAlarm(Date.now() + (period === 'month' ? 40 : period === 'week' ? 9 : 2) * 86400000);
    return next.ms;
  }
  async alarm() { await this.ctx.storage.deleteAll(); }
}
