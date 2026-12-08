// Recorrido de visitas en las landings de www.parcelasconrio.cl (sin datos personales).
// POST (desde el sitio): una fila por visita en Workers KV (binding WA, prefijo v:), se sobrescribe si la visita sigue.
// GET ?stats=1 (desde este tablero): devuelve todas las filas para armar el embudo de abandono.
const ORIGENES = /^https:\/\/(www\.)?parcelasconrio\.cl$/;
const DIAS = 120;
const s = (v, n) => String(v == null ? '' : v).slice(0, n);
const n = (v, max) => Math.max(0, Math.min(max, Math.round(Number(v) || 0)));

export async function onRequest({ request, env }) {
  if (!env.WA) return new Response('KV no configurado', { status: 500 });
  const url = new URL(request.url);

  if (request.method === 'POST') {
    const origin = request.headers.get('Origin') || '';
    if (!ORIGENES.test(origin)) return new Response(null, { status: 403 });
    let b;
    try { b = JSON.parse(await request.text()); } catch { return new Response(null, { status: 400 }); }
    const v = s(b.v, 20), ts = s(b.ts, 30);
    if (!/^[a-z0-9]{6,20}$/.test(v) || !/^\d{4}-\d\d-\d\dT/.test(ts)) return new Response(null, { status: 400 });
    const meta = {
      ts, pag: s(b.pag, 60), proy: s(b.proy, 30), promo: s(b.promo, 20), src: s(b.src, 20), camp: s(b.camp, 40), cont: s(b.cont, 40),
      dev: b.dev === 'm' ? 'm' : 'd', t: n(b.t, 1800), sc: n(b.sc, 100), deep: n(b.deep, 30), ult: n(b.ult, 30),
      lab: s(b.lab, 420), acc: s(String(b.acc || '').replace(/[^a-z]/g, ''), 8),
    };
    await env.WA.put(`v:${ts.slice(0, 10)}:${v}`, '1', { metadata: meta, expirationTtl: DIAS * 86400 });
    return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': origin } });
  }

  if (request.method === 'GET' && url.searchParams.get('stats')) {
    const rows = [];
    let cursor;
    do {
      const r = await env.WA.list({ prefix: 'v:', cursor, limit: 1000 });
      r.keys.forEach(k => k.metadata && rows.push(k.metadata));
      cursor = r.list_complete ? null : r.cursor;
    } while (cursor && rows.length < 30000);
    return new Response(JSON.stringify({ rows }), {
      headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' },
    });
  }
  return new Response(null, { status: 405 });
}
