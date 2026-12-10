// 21Mentor spelserver: en Durable Object per bord. Bordet finns bara medan någon spelar och raderas sedan.
import { DurableObject } from 'cloudflare:workers';
import { Game, newTable } from './game.js';

const ORIGINS = /^https:\/\/(21mentor\.com|www\.21mentor\.com|rostfri\.github\.io)$|^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/;
const IDLE_MS = 30 * 60 * 1000;

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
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
    } else if (!this.state) return fail('notfound');
    const g = this.game();
    if (g.join(id) < 0) return fail('full');
    server.serializeAttachment({ id });
    await this.commit();
    return new Response(null, { status: 101, webSocket: client });
  }

  async webSocketMessage(ws, msg) {
    if (!this.state || typeof msg !== 'string' || msg.length > 200) return;
    let m; try { m = JSON.parse(msg); } catch { return; }
    const { id } = ws.deserializeAttachment() || {}, g = this.game();
    if (m.t === 'ready') g.ready(id);
    else if (m.t === 'act') g.act(id, String(m.a));
    else if (m.t === 'leave') { g.drop(id, true); ws.close(1000, 'left'); }
    else if (m.t === 'ping') { ws.send('{"t":"pong"}'); return; }
    await this.commit();
  }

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
