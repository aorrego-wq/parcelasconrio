// API de Conversiones de Meta para www.parcelasconrio.cl.
// El sitio envía aquí una copia de cada Lead (datos ya cifrados con SHA-256 en el navegador) y este
// endpoint la reenvía a Meta junto con la IP y el navegador del visitante. Meta descarta el duplicado
// del píxel por event_id. Sin la variable privada META_CAPI_TOKEN no hace nada.
const PIXEL = '1640915587448122';
const ORIGENES = /^https:\/\/(www\.)?parcelasconrio\.cl$/;
const EVENTOS = new Set(['Lead', 'SubmitApplication', 'Contact', 'Schedule', 'InitiateCheckout']);
const CAMPOS = ['em', 'ph', 'fn', 'ln', 'ct', 'country', 'external_id'];
const hex64 = /^[a-f0-9]{64}$/;

const cors = origin => ({ 'Access-Control-Allow-Origin': origin, 'Access-Control-Allow-Methods': 'POST', 'Vary': 'Origin' });

export async function onRequest({ request, env }) {
  const origin = request.headers.get('Origin') || '';
  if (!ORIGENES.test(origin)) return new Response(null, { status: 403 });
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(origin) });
  if (request.method !== 'POST') return new Response(null, { status: 405 });
  if (!env.META_CAPI_TOKEN) return new Response(null, { status: 204, headers: { ...cors(origin), 'X-Capi': 'off' } });

  let b;
  try { b = JSON.parse(await request.text()); } catch { return new Response(null, { status: 400 }); }
  if (!EVENTOS.has(b.event_name) || !b.event_id) return new Response(null, { status: 400 });

  const u = b.user_data || {}, user_data = {
    client_ip_address: request.headers.get('CF-Connecting-IP') || undefined,
    client_user_agent: request.headers.get('User-Agent') || undefined,
  };
  for (const k of CAMPOS) {
    const v = String(u[k] || '');
    if (!v) continue;
    // external_id llega sin cifrar (identificador anónimo); el resto debe venir ya cifrado
    if (k === 'external_id') user_data[k] = [v.slice(0, 64)];
    else if (hex64.test(v)) user_data[k] = [v];
  }
  if (u.fbp) user_data.fbp = String(u.fbp).slice(0, 200);
  if (u.fbc) user_data.fbc = String(u.fbc).slice(0, 300);

  const cd = b.custom_data || {}, custom_data = {};
  if (cd.content_name) custom_data.content_name = String(cd.content_name).slice(0, 200);
  if (Array.isArray(cd.content_ids)) custom_data.content_ids = cd.content_ids.slice(0, 5).map(String);
  if (cd.value) { custom_data.value = Number(cd.value) || undefined; custom_data.currency = cd.currency || 'CLP'; }

  const src = String(b.event_source_url || '');
  const evento = {
    event_name: b.event_name, event_id: String(b.event_id).slice(0, 100),
    event_time: Math.floor(Date.now() / 1000), action_source: 'website',
    event_source_url: /^https:\/\/(www\.)?parcelasconrio\.cl\//.test(src) ? src.slice(0, 500) : 'https://www.parcelasconrio.cl/',
    user_data, custom_data,
  };
  const payload = { data: [evento] };
  if (env.META_TEST_CODE) payload.test_event_code = env.META_TEST_CODE;

  const r = await fetch(`https://graph.facebook.com/v21.0/${PIXEL}/events?access_token=${encodeURIComponent(env.META_CAPI_TOKEN)}`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
  });
  return new Response(null, { status: r.ok ? 204 : 502, headers: cors(origin) });
}
