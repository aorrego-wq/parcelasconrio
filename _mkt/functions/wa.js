// Registro de contactos por WhatsApp desde las landings de www.parcelasconrio.cl.
// POST (desde el sitio): guarda {ref, tel, página, proyecto, lote, utm} en Workers KV (binding WA).
// GET ?stats=1 (desde este tablero): devuelve totales y la lista reciente con el celular ENMASCARADO
// (el tablero es público). El número completo solo llega por correo al equipo y en el propio WhatsApp.
const ORIGENES = /^https:\/\/(www\.)?parcelasconrio\.cl$/;
const DIAS = 400; // los registros se borran solos después de este plazo
const s = (v, n) => String(v == null ? '' : v).slice(0, n);

function mask(tel) {
  const d = String(tel || '').replace(/\D/g, '');
  if (d.length < 8) return '';
  if (d.length < 10) return '···· ' + d.slice(-4);
  return '+' + d.slice(0, d.length - 9) + ' ' + d.slice(-9, -8) + ' ···· ' + d.slice(-4);
}

export async function onRequest({ request, env }) {
  if (!env.WA) return new Response('KV no configurado', { status: 500 });
  const url = new URL(request.url);

  if (request.method === 'POST') {
    const origin = request.headers.get('Origin') || '';
    if (!ORIGENES.test(origin)) return new Response(null, { status: 403 });
    let b;
    try { b = JSON.parse(await request.text()); } catch { return new Response(null, { status: 400 }); }
    const ref = s(b.ref, 16);
    if (!/^PCR-[A-Z0-9]{4,8}$/.test(ref)) return new Response(null, { status: 400 });
    let tel = String(b.tel || '').replace(/\D/g, '');
    if (tel.length === 9 && tel[0] === '9') tel = '56' + tel;
    if (tel && (tel.length < 10 || tel.length > 15)) tel = '';
    const ts = new Date().toISOString();
    const meta = {
      ref, ts, tel, pag: s(b.pagina, 80), proy: s(b.proyecto, 40), lote: s(b.lote, 20), cta: s(b.cta, 40),
      src: s(b.utm_source, 30), camp: s(b.utm_campaign, 60), cont: s(b.utm_content, 60), promo: s(b.promo, 30),
    };
    // Todo va en la metadata (máx. 1 KB) para poder listar sin leer cada valor.
    await env.WA.put(`wa:${ts}:${ref}`, '1', { metadata: meta, expirationTtl: DIAS * 86400 });
    return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': origin } });
  }

  if (request.method === 'GET' && url.searchParams.get('stats')) {
    const rows = [];
    let cursor;
    do {
      const r = await env.WA.list({ prefix: 'wa:', cursor, limit: 1000 });
      r.keys.forEach(k => k.metadata && rows.push(k.metadata));
      cursor = r.list_complete ? null : r.cursor;
    } while (cursor && rows.length < 20000);
    const out = rows.map(m => ({ ...m, tel: mask(m.tel), con_tel: !!m.tel }));
    out.sort((a, b) => (a.ts < b.ts ? 1 : -1));
    return new Response(JSON.stringify({ rows: out }), {
      headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' },
    });
  }
  return new Response(null, { status: 405 });
}
