"""Landings de campaña (Meta Ads) y política de privacidad.

Las landings son páginas enfocadas en un solo proyecto, sin menú, con el
formulario arriba y noindex: se usan solo como destino de los anuncios.
Llevan data-proyecto en <html> para que el píxel identifique el proyecto.
"""
from common import ICONS, MAIL, WA, WA_TXT, esc, head, lead_form, root, wa_link, write

LANDINGS = [
    {
        "path": "lp/horizontes-de-manihuales.html", "slug": "horizontes-de-manihuales",
        "eyebrow": "Patagonia · Región de Aysén · Venta en verde",
        "h1": "Tu parcela frente al <em>río Mañihuales</em>",
        "lead": "Parcelas de 0,53 a 1 ha con acceso por camino público, a 10 minutos de Villa Mañihuales y 1 h 10 min de Coyhaique.",
        "chips": [("3", "parcelas disponibles"), ("$24.900.000", "solo en diciembre"), ("24 cuotas", "crédito directo sin interés")],
        "form_title": "Recibe precios, plano y formas de pago",
        "wa": "Hola, vi el anuncio de Horizontes de Mañihuales. ¿Me envían precios y disponibilidad?",
        "title": "Horizontes de Mañihuales · Parcelas frente al río a $24.900.000 solo en diciembre",
        "desc": "Parcelas de 0,53 a 1 ha frente al río Mañihuales, Patagonia. Solo en diciembre, parcelas 1 y 2 a $24.900.000, con crédito directo: 50% de pie y 24 cuotas en UF sin interés.",
        "benefits": [
            ("river", "Frente al río", "Parcelas con vista y cercanía al río Mañihuales, entre árboles nativos."),
            ("road", "Camino público", "Acceso por camino público, a 10 minutos de Villa Mañihuales."),
            ("key", "Crédito directo", "50% de pie y el saldo en 24 cuotas en UF, sin intereses ni banco."),
            ("doc", "Asesoría legal", "Te acompañamos en todo el proceso de compra con nuestro staff de abogados."),
        ],
    },
    {
        "path": "lp/san-clemente.html", "slug": "dona-cecilia",
        "eyebrow": "Región del Maule · San Clemente",
        "h1": "Últimas 6 parcelas de 5.000 m² en <em>San Clemente</em>",
        "lead": "Entre praderas y cerros, con acceso por la ruta asfaltada K-455, a 35 minutos de Talca y 30 del lago Colbún.",
        "chips": [("$19.500.000", "precio al contado"), ("5.000 m²", "cada parcela"), ("Rol propio", "subdivisión aprobada por el SAG")],
        "form_title": "Recibe precios, plano y disponibilidad",
        "wa": "Hola, vi el anuncio de las parcelas en San Clemente. ¿Me envían precios y disponibilidad?",
        "title": "Parcelas en San Clemente · Últimas 6 de 5.000 m² a $19.500.000",
        "desc": "Últimas 6 parcelas de 5.000 m² en San Clemente, Región del Maule. $19.500.000 al contado o crédito directo con 50% de pie y 24 cuotas sin interés.",
        "benefits": [
            ("road", "Ruta asfaltada", "Acceso por la ruta K-455, que une San Clemente con Pelarco."),
            ("doc", "SAG y rol propio", "Subdivisión aprobada por el SAG; cada parcela con rol propio."),
            ("bolt", "Empalme eléctrico", "El proyecto contempla un empalme eléctrico para cada parcela."),
            ("key", "Crédito directo", "50% de pie y el saldo en 24 cuotas en UF, sin intereses ni banco."),
        ],
    },
]

CSS = """<style>
.lp-top{position:sticky;top:0;z-index:50;background:rgba(255,253,249,.97);backdrop-filter:blur(10px);box-shadow:0 6px 24px -14px rgba(20,28,59,.35)}
.lp-top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-block:8px}
.lp-top .brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--night);font-family:var(--display);font-weight:600;line-height:1.1}
.lp-top .brand img{height:44px;width:auto}
.lp-top .brand small{display:block;font-family:var(--body,inherit);font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700}
.lp-top .btn{padding:11px 18px;font-size:.88rem}
.lp-hero{position:relative;color:#fff;overflow:hidden;isolation:isolate}
.lp-hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.lp-hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(100deg,rgba(20,28,59,.88) 0%,rgba(20,28,59,.6) 50%,rgba(20,28,59,.35) 100%)}
.lp-hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center;padding-block:64px}
.lp-hero h1{color:#fff;font-size:clamp(2.2rem,4.6vw,3.6rem)}
.lp-hero h1 em{font-style:italic;color:var(--sun);font-weight:400}
.lp-hero .lead{color:rgba(255,255,255,.9);margin-top:18px;font-size:1.12rem;max-width:34em}
.lp-chips{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:28px;max-width:560px}
.lp-chips div{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);border-radius:14px;padding:14px;backdrop-filter:blur(4px)}
.lp-chips b{display:block;font-family:var(--display);font-size:1.3rem;font-weight:500;color:#fff;line-height:1.1}
.lp-chips span{display:block;font-size:.8rem;color:rgba(255,255,255,.8);margin-top:4px}
.lp-hero .hero-ctas{margin-top:28px}
.lp-hero form.lead-form{color:var(--ink,#1d2433)}
.lp-benefits{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.lp-benefits div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px}
.lp-benefits .ic{display:inline-flex;width:44px;height:44px;border-radius:12px;background:var(--cream);color:var(--night);align-items:center;justify-content:center}
.lp-benefits .ic svg{width:24px;height:24px}
.lp-benefits h3{font-size:1.2rem;margin-top:12px}
.lp-benefits p{margin:6px 0 0;color:var(--muted);font-size:.95rem}
.lp-cta{background:var(--night);color:#fff;text-align:center}
.lp-cta h2{color:#fff}
.lp-cta p{color:rgba(255,255,255,.85);max-width:40em;margin:14px auto 0}
.lp-cta .hero-ctas{justify-content:center}
.lp-foot{background:var(--night);color:rgba(255,255,255,.7);font-size:.85rem;padding:22px 0;border-top:1px solid rgba(255,255,255,.12)}
.lp-foot .wrap{display:flex;gap:16px;flex-wrap:wrap;justify-content:space-between}
.lp-foot a{color:#fff}
@media (max-width:960px){.lp-hero .wrap{grid-template-columns:1fr;padding-block:40px}.lp-benefits{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.lp-chips{grid-template-columns:1fr 1fr 1fr;gap:8px}.lp-chips div{padding:10px}.lp-chips b{font-size:1.02rem}.lp-benefits{grid-template-columns:1fr}.lp-top .brand span{display:none}}
</style>
"""


def landing(b, cfg):
    path = cfg["path"]
    p = next(x for x in b.PROJECTS if x["slug"] == cfg["slug"])
    r = root(path)
    lang = "es"
    html = head(lang, path, path, cfg["title"], cfg["desc"], b.IMG[p["img"]]["src"], noindex=True)
    html = html.replace('<html lang="es"', f'<html lang="es" data-proyecto="{p["slug"]}"', 1)
    html = html.replace("</head>", CSS + "</head>", 1)
    wa = wa_link(cfg["wa"])
    chips = "".join(f"<div><b>{v}</b><span>{t}</span></div>" for v, t in cfg["chips"])
    bens = "".join(f'<div><span class="ic">{ICONS[i]}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in cfg["benefits"])
    form = lead_form(lang, b.PROJECT_NAMES, p["name"], cfg["form_title"]).replace(
        '<input type="hidden" name="simulacion" value="">',
        f'<input type="hidden" name="simulacion" value=""><input type="hidden" name="origen" value="Landing campaña {esc(p["name"])}">', 1).replace(
        "Nueva consulta · Parcelas con Río", f"Lead campaña · {esc(p['name'])}", 1).replace(
        '<form class="lead-form"', '<form class="lead-form" id="formulario"', 1)
    if p["slug"] == "horizontes-de-manihuales":
        detalle = b.manihuales_section(path, lang)
    else:
        detalle = b.dona_cecilia_section(path, p, lang)
    body = f"""<header class="lp-top">
  <div class="wrap">
    <a class="brand" href="{r}" data-cta="lp-logo"><img src="{r}assets/img/marca/logo.png" width="397" height="400" alt="El Roble Inmobiliaria"><span>Parcelas con Río<small>Inmobiliaria El Roble</small></span></a>
    <a class="btn btn-sun" href="{wa}" target="_blank" rel="noopener" data-cta="lp-header-whatsapp">{ICONS['wa']}<span>WhatsApp</span></a>
  </div>
</header>
<main id="contenido">
<section class="lp-hero">
  {b.img(path, p['img'], lang, eager=True)}
  <div class="wrap">
    <div>
      <span class="eyebrow light">{cfg['eyebrow']}</span>
      <h1>{cfg['h1']}</h1>
      <p class="lead">{cfg['lead']}</p>
      <div class="lp-chips">{chips}</div>
      <div class="hero-ctas">
        <a class="btn btn-sun" href="{wa}" target="_blank" rel="noopener" data-cta="lp-hero-whatsapp">{ICONS['wa']}Hablar por WhatsApp</a>
        <a class="btn btn-ghost" href="#detalle" data-cta="lp-hero-ver-precios">Ver parcelas y precios</a>
      </div>
    </div>
    {form}
  </div>
</section>
<section>
  <div class="wrap"><div class="lp-benefits">{bens}</div></div>
</section>
<div id="detalle"></div>
{detalle}
{b.gallery_section(path, p, lang)}
{b.map_section(path, p, lang)}
<section class="lp-cta">
  <div class="wrap">
    <h2>Quedan pocas parcelas disponibles</h2>
    <p>Escríbenos y te enviamos el plano, la disponibilidad actualizada y te ayudamos a coordinar una visita al terreno.</p>
    <div class="hero-ctas">
      <a class="btn btn-sun" href="{wa}" target="_blank" rel="noopener" data-cta="lp-final-whatsapp">{ICONS['wa']}WhatsApp {WA_TXT}</a>
      <a class="btn btn-ghost" href="#formulario" data-cta="lp-final-formulario">Dejar mis datos</a>
    </div>
  </div>
</section>
</main>
<footer class="lp-foot">
  <div class="wrap"><span>© 2026 Inmobiliaria El Roble · <a href="{r}">parcelasconrio.cl</a></span><span><a href="{r}privacidad">Política de privacidad</a> · <a href="mailto:{MAIL}">{MAIL}</a></span></div>
</footer>
<a class="wa-float" href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp" data-cta="lp-flotante-whatsapp">{ICONS['wa']}</a>
<script src="{r}assets/js/main.js?v={b_asset('assets/js/main.js')}" defer></script>
</body>
</html>
"""
    write(path, html + body)


def b_asset(p):
    from common import asset_version
    return asset_version(p)


PRIVACY = {
    "es": ("Política de privacidad", [
        ("Quién es responsable de tus datos", "Inmobiliaria El Roble, que comercializa los proyectos publicados en parcelasconrio.cl y terrazasdelfraile.cl. Para cualquier consulta sobre tus datos escríbenos a <a href=\"mailto:{mail}\">{mail}</a> o por WhatsApp al {wa}."),
        ("Qué datos recogemos", "Los que nos entregas en los formularios del sitio o de nuestros anuncios en Facebook e Instagram: nombre, correo, teléfono o WhatsApp, ciudad, proyecto de interés, mensaje y, si usas el simulador, la simulación de crédito. En las páginas de campaña, si tocas el botón de WhatsApp te pedimos confirmar tu celular para que un asesor te responda; puedes saltar ese paso."),
        ("Para qué los usamos", "Para responder tu consulta, enviarte precios, planos y disponibilidad y coordinar visitas. Solo si lo autorizas expresamente (la casilla es opcional y viene sin marcar) te enviaremos novedades, nuevos proyectos y promociones. No vendemos ni cedemos tus datos a terceros."),
        ("Herramientas de medición y publicidad", "El sitio usa el píxel de Meta para medir visitas y consultas y para mostrar anuncios de nuestros proyectos a personas que ya visitaron el sitio. Meta puede usar cookies o identificadores del navegador para esto. Cuando envías un formulario, compartimos con Meta tu correo, teléfono, nombre y ciudad cifrados (en forma de código irreversible, no legibles) solo para medir qué anuncios generan consultas. También usamos Google Analytics para medir de forma agregada cómo se usan parcelasconrio.cl y terrazasdelfraile.cl. En las páginas de campaña registramos además, sin datos personales, hasta qué sección llega cada visita y cuánto tiempo permanece, para mejorar las páginas. Puedes limitarlo desde la configuración de anuncios de tu cuenta de Facebook o Instagram, o bloqueando cookies de terceros en tu navegador."),
        ("Servicios que usamos", "Los formularios se envían por correo mediante FormSubmit. Los formularios instantáneos de Facebook e Instagram son gestionados por Meta Platforms. Ambos tratan los datos solo para entregárnoslos."),
        ("Cuánto tiempo los guardamos", "Mientras dure la atención de tu consulta y la relación comercial, y luego por el plazo que exija la ley. Si autorizaste promociones, hasta que te des de baja."),
        ("Tus derechos", "Puedes pedir acceso, rectificación, eliminación u oposición al uso de tus datos, y retirar la autorización de promociones cuando quieras, escribiendo a <a href=\"mailto:{mail}\">{mail}</a>. Respondemos conforme a la Ley 19.628 sobre protección de la vida privada y sus modificaciones."),
    ]),
    "en": ("Privacy policy", [
        ("Who is responsible for your data", "Inmobiliaria El Roble, which sells the projects published on parcelasconrio.cl and terrazasdelfraile.cl. For any question about your data, write to <a href=\"mailto:{mail}\">{mail}</a> or on WhatsApp at {wa}."),
        ("What data we collect", "The data you give us in the forms on this site or in our Facebook and Instagram ads: name, email, phone or WhatsApp, city, project of interest, message and, if you use the simulator, your financing simulation. On campaign pages, if you tap the WhatsApp button we ask you to confirm your mobile number so an advisor can reply; you can skip this step."),
        ("What we use it for", "To answer your inquiry, send you prices, plans and availability, and arrange visits. Only if you expressly agree (the box is optional and unticked) will we send you news, new projects and offers. We do not sell or transfer your data to third parties."),
        ("Measurement and advertising tools", "The site uses the Meta pixel to measure visits and inquiries and to show ads for our projects to people who have visited the site. Meta may use cookies or browser identifiers for this. When you submit a form, we share your email, phone, name and city with Meta in encrypted form (an irreversible code, not readable) only to measure which ads generate inquiries. We also use Google Analytics to measure, in aggregate, how parcelasconrio.cl and terrazasdelfraile.cl are used. On campaign pages we also record, without personal data, how far each visit scrolls and how long it stays, to improve the pages. You can limit it in the ad settings of your Facebook or Instagram account, or by blocking third-party cookies in your browser."),
        ("Services we use", "Forms are sent by email through FormSubmit. Facebook and Instagram instant forms are handled by Meta Platforms. Both process the data only to deliver it to us."),
        ("How long we keep it", "For as long as we handle your inquiry and the commercial relationship, and then for the period required by law. If you agreed to offers, until you unsubscribe."),
        ("Your rights", "You can request access, correction, deletion or objection to the use of your data, and withdraw your consent to offers at any time, by writing to <a href=\"mailto:{mail}\">{mail}</a>. We respond in accordance with Chilean Law 19,628 on the protection of private life and its amendments."),
    ]),
}


def privacy(b, lang):
    title, items = PRIVACY[lang]
    secs = "".join(f"<h2 style=\"font-size:1.5rem;margin-top:36px\">{h}</h2><p>{t.format(mail=MAIL, wa=WA_TXT)}</p>" for h, t in items)

    def body(path):
        return f"""<section style="padding-top:150px">
  <div class="wrap" style="max-width:820px">
    <span class="eyebrow">Inmobiliaria El Roble</span>
    <h1 style="font-size:clamp(2.2rem,4vw,3rem)">{title}</h1>
    <p class="lead" style="margin-top:12px">{'Última actualización: noviembre de 2026.' if lang == 'es' else 'Last updated: November 2026.'}</p>
    {secs}
  </div>
</section>"""
    b.page(lang, ("privacidad.html", "en/privacy.html"), f"{title} | Parcelas con Río",
           title + (" de Inmobiliaria El Roble: qué datos recogemos y cómo los usamos." if lang == "es" else " of Inmobiliaria El Roble: what data we collect and how we use it."),
           "assets/img/marca/logo.png", body, solid=True)


def generate(b):
    for cfg in LANDINGS:
        landing(b, cfg)
    promo_landing(b)
    for lang in ("es", "en"):
        privacy(b, lang)


# ---------------------------------------------------------------------------
# Landing SOLO de la promoción de diciembre (embudo Meta Ads → landing → WhatsApp/formulario → remarketing).
# Se despublica el 01-01-2027 junto con la vuelta del precio a $28.000.000 (quitar de generate() y borrar el html).
PROMO = {
    "path": "lp/promo-diciembre-manihuales.html",
    "fin": "2026-12-31T23:59:59-03:00",
    "wa": "Hola, quiero la promoción de diciembre en Mañihuales (parcelas 1 y 2 a $24.900.000) 🙌",
    "precio": 24900000, "antes": 28000000,
}

PROMO_CSS = """<style>
.pr-price{margin-top:22px;display:inline-flex;flex-direction:column;gap:6px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.28);border-radius:18px;padding:16px 22px;backdrop-filter:blur(4px)}
.pr-price .was{font-size:1.05rem;color:rgba(255,255,255,.85);display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.pr-price .was s{font-size:1.5rem;font-weight:700;color:#fff;text-decoration-color:#e0483d;text-decoration-thickness:3px}
.pr-price .down{background:#c8372d;color:#fff;font-weight:800;font-size:.85rem;padding:4px 10px;border-radius:999px}
.pr-price .now{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;font-weight:800;color:var(--sun)}
.pr-price b{font-size:clamp(2.4rem,5.4vw,3.6rem);line-height:1;font-weight:800;color:#fff;font-variant-numeric:lining-nums;letter-spacing:-.01em}
.pr-count{display:flex;gap:10px;margin-top:20px;align-items:center;flex-wrap:wrap}
.pr-count>span{font-size:.85rem;color:rgba(255,255,255,.85);margin-right:4px}
.pr-count div{background:#fff;color:var(--night);border-radius:12px;min-width:64px;padding:8px 6px;text-align:center}
.pr-count b{display:block;font-size:1.5rem;line-height:1;font-variant-numeric:tabular-nums}
.pr-count small{font-size:.68rem;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}
.pr-lots{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.pr-lot{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px}
.pr-lot h3{font-size:1.5rem}
.pr-lot dl{display:grid;grid-template-columns:auto 1fr;gap:6px 16px;margin:14px 0 0}
.pr-lot dt{color:var(--muted)}.pr-lot dd{margin:0;font-weight:700;text-align:right}
.pr-lot .p{margin-top:16px;padding-top:14px;border-top:1px dashed var(--line);display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap}
.pr-lot .p s{color:var(--muted)}.pr-lot .p b{font-size:1.6rem;color:var(--night)}
.pr-plan{display:grid;grid-template-columns:.8fr 1.2fr;gap:36px;align-items:start}
.pr-plan img{border-radius:18px;width:100%;height:auto}
.pr-pay{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}
.pr-pay div{background:var(--cream);border-radius:16px;padding:20px;text-align:center}
.pr-pay span{display:block;font-size:.85rem;color:var(--muted)}
.pr-pay b{display:block;font-size:1.6rem;margin-top:4px;color:var(--night)}
.pr-note{font-size:.85rem;color:var(--muted);margin-top:12px}
.pr-faq details{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin-top:10px}
.pr-faq summary{font-weight:700;cursor:pointer}
.pr-faq p{margin:10px 0 0;color:var(--muted)}
@media (max-width:860px){.pr-lots,.pr-plan,.pr-pay{grid-template-columns:1fr}}
@media (max-width:560px){.pr-count{gap:8px}.pr-count>span{flex-basis:100%;margin:0}.pr-count div{flex:1;min-width:0;max-width:96px}.pr-count b{font-size:1.35rem}.lp-hero .hero-ctas .btn{width:100%;justify-content:center;padding-inline:18px}}
</style>
"""


def promo_landing(b):
    from faqs import LEGAL_ES, VISITA_ES
    cfg = PROMO
    path = cfg["path"]
    p = next(x for x in b.PROJECTS if x["slug"] == "horizontes-de-manihuales")
    r = root(path)
    lang = "es"
    money = lambda n: "$" + f"{n:,}".replace(",", ".")
    pie = cfg["precio"] // 2
    cuota = round((cfg["precio"] - pie) / 24)
    baja = cfg["antes"] - cfg["precio"]
    title = "Promoción diciembre · Parcelas frente al río Mañihuales a $24.900.000"
    desc = "Solo en diciembre: parcelas 1 y 2 de Horizontes de Mañihuales a $24.900.000 (precio normal $28.000.000). 0,50 ha útiles frente al río, 50% de pie y 24 cuotas sin interés."
    html = head(lang, path, path, title, desc, "assets/img/anuncios/manihuales-promo-diciembre-feed-v2.jpg", noindex=True)
    html = html.replace('<html lang="es"', '<html lang="es" data-proyecto="horizontes-de-manihuales" data-promo="diciembre-2026"', 1)
    html = html.replace("</head>", CSS + PROMO_CSS + "</head>", 1)
    wa = wa_link(cfg["wa"])
    form = lead_form(lang, b.PROJECT_NAMES, p["name"], "¿Prefieres que te llamemos? Déjanos tus datos").replace(
        '<input type="hidden" name="simulacion" value="">',
        '<input type="hidden" name="simulacion" value=""><input type="hidden" name="origen" value="Landing promo diciembre Mañihuales">', 1).replace(
        "Nueva consulta · Parcelas con Río", "Lead PROMO DICIEMBRE · Horizontes de Mañihuales", 1).replace(
        '<form class="lead-form"', '<form class="lead-form" id="formulario" data-form="promo-diciembre-manihuales"', 1).replace(
        'placeholder="Me gustaría visitar el terreno…"', 'placeholder="Quiero la promoción de diciembre (parcela 1 o 2)…"', 1)
    lots = ""
    for n, tot, serv, util, price, res in b.MANIHUALES_LOTS:
        if n not in ("1", "2"):
            continue
        lots += f"""<div class="pr-lot"><span class="pill ok">Disponible</span><h3>Parcela {n}</h3>
      <dl><dt>Superficie total</dt><dd>{tot}</dd><dt>Servidumbre</dt><dd>{serv}</dd><dt>Superficie útil</dt><dd>{util}</dd></dl>
      <div class="p"><s>{money(cfg['antes'])}</s><b>{money(price)}</b></div>
      <a class="btn btn-sun" style="margin-top:16px;width:100%;justify-content:center" href="{wa_link(f'Hola, quiero la promoción de diciembre para la parcela {n} de Mañihuales ($24.900.000) 🙌')}" target="_blank" rel="noopener" data-cta="promo-parcela-{n}-whatsapp">{ICONS['wa']}Quiero la parcela {n}</a></div>"""
    faqs = [
        ("¿Hasta cuándo vale el precio de $24.900.000?", "Hasta el 31 de diciembre de 2026, solo para las parcelas 1 y 2. Desde el 1 de enero vuelven a su precio normal de $28.000.000."),
        ("¿Cómo reservo la promoción?", "Escríbenos por WhatsApp o deja tus datos. Te enviamos el plano, te explicamos los pasos y coordinamos la reserva dentro de diciembre."),
        ("¿Puedo pagar en cuotas con el precio rebajado?", f"Sí. Con crédito directo pagas 50% de pie ({money(pie)}) y el saldo en 24 cuotas en UF, sin intereses: unos {money(cuota)} al mes. También aceptamos contado y crédito bancario."),
        ("¿El proyecto tiene aprobación del SAG?", "Está en venta en verde mientras se obtiene la aprobación del SAG. Comprar en esta etapa permite acceder a los precios actuales."),
        ("¿Dónde está?", "En la Región de Aysén, frente al río Mañihuales, a 10 minutos de Villa Mañihuales y 1 hora y 10 minutos al norte de Coyhaique, con acceso por camino público."),
        ("¿Puedo visitar el terreno?", VISITA_ES),
        ("¿Tienen asesoría legal para la compra?", LEGAL_ES),
    ]
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    count = """<div class="pr-count" data-fin="%s"><span>La promoción termina en</span><div><b data-u="d">--</b><small>días</small></div><div><b data-u="h">--</b><small>horas</small></div><div><b data-u="m">--</b><small>min</small></div></div>""" % cfg["fin"]
    body = f"""<header class="lp-top">
  <div class="wrap">
    <a class="brand" href="{r}" data-cta="lp-logo"><img src="{r}assets/img/marca/logo.png" width="397" height="400" alt="El Roble Inmobiliaria"><span>Parcelas con Río<small>Inmobiliaria El Roble</small></span></a>
    <a class="btn btn-sun" href="{wa}" target="_blank" rel="noopener" data-cta="promo-header-whatsapp">{ICONS['wa']}<span>Quiero la promoción</span></a>
  </div>
</header>
<main id="contenido">
<section class="lp-hero">
  {b.img(path, p['img'], lang, eager=True)}
  <div class="wrap">
    <div>
      <span class="eyebrow light">Solo en diciembre · Horizontes de Mañihuales · Aysén</span>
      <h1>Tu parcela frente al <em>río Mañihuales</em>, con precio de diciembre</h1>
      <p class="lead">Parcelas 1 y 2: 0,50 ha útiles cada una, entre árboles nativos y con acceso por camino público, a 1 h 10 min de Coyhaique.</p>
      <div class="pr-price">
        <span class="was">Precio normal <s>{money(cfg['antes'])}</s><span class="down">Baja {money(baja)}</span></span>
        <span class="now">Precio diciembre</span>
        <b>{money(cfg['precio'])}</b>
      </div>
      {count}
      <div class="hero-ctas">
        <a class="btn btn-sun" href="{wa}" target="_blank" rel="noopener" data-cta="promo-hero-whatsapp">{ICONS['wa']}Quiero la promoción por WhatsApp</a>
      </div>
    </div>
    {form}
  </div>
</section>
<section>
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Las parcelas en promoción</span><h2>Parcela 1 y parcela 2</h2></div>
    <div class="pr-lots">{lots}</div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap pr-plan">
    <figure>{b.img(path, 'plano_manihuales', lang)}<figcaption>Plano referencial del loteo.</figcaption></figure>
    <div>
      <span class="eyebrow">Cuánto pagas</span>
      <h2>{money(cfg['precio'])} con crédito directo, sin banco</h2>
      <div class="pr-pay">
        <div><span>Pie (50%)</span><b>{money(pie)}</b></div>
        <div><span>24 cuotas de aprox.</span><b>{money(cuota)}</b></div>
        <div><span>Intereses</span><b>$0</b></div>
      </div>
      <p class="pr-note">Cuotas expresadas en UF; su valor en pesos varía según la UF aplicable. También puedes pagar al contado o con crédito bancario.</p>
      <ul class="ticks" style="margin-top:18px">
        <li>Frente al río Mañihuales, con árboles nativos.</li>
        <li>Acceso por camino público, a 10 minutos de Villa Mañihuales.</li>
        <li>En venta en verde mientras se obtiene la aprobación del SAG.</li>
        <li>Asesoría legal de nuestro equipo de abogados en toda la compra.</li>
      </ul>
      <div class="hero-ctas"><a class="btn btn-night" href="{r}simulador-credito-directo?proyecto=Horizontes+de+Ma%C3%B1ihuales" data-cta="promo-simulador">Simular mi crédito</a></div>
    </div>
  </div>
</section>
{b.gallery_section(path, p, lang)}
{b.map_section(path, p, lang)}
<section class="pr-faq">
  <div class="wrap" style="max-width:820px">
    <div class="section-head"><span class="eyebrow">Preguntas frecuentes</span><h2>Lo que más nos preguntan de la promoción</h2></div>
    {faq_html}
  </div>
</section>
<section class="lp-cta">
  <div class="wrap">
    <h2>El precio de {money(cfg['precio'])} termina el 31 de diciembre</h2>
    <p>Son solo dos parcelas. Escríbenos y te enviamos el plano, la disponibilidad y los pasos para reservar.</p>
    <div class="hero-ctas">
      <a class="btn btn-sun" href="{wa}" target="_blank" rel="noopener" data-cta="promo-final-whatsapp">{ICONS['wa']}Quiero la promoción</a>
      <a class="btn btn-ghost" href="#formulario" data-cta="promo-final-formulario">Prefiero que me llamen</a>
    </div>
  </div>
</section>
</main>
<footer class="lp-foot">
  <div class="wrap"><span>© 2026 Inmobiliaria El Roble · <a href="{r}">parcelasconrio.cl</a> · Precio válido hasta el 31-12-2026 para las parcelas 1 y 2.</span><span><a href="{r}privacidad">Política de privacidad</a> · <a href="mailto:{MAIL}">{MAIL}</a></span></div>
</footer>
<a class="wa-float" href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp" data-cta="promo-flotante-whatsapp">{ICONS['wa']}</a>
<script>(function(){{var c=document.querySelector('.pr-count');if(!c)return;var fin=new Date(c.getAttribute('data-fin')).getTime();
function t(){{var s=Math.max(0,Math.floor((fin-Date.now())/1000));if(!s){{c.innerHTML='<span>La promoción terminó</span>';return}}
var v={{d:Math.floor(s/86400),h:Math.floor(s%86400/3600),m:Math.floor(s%3600/60)}};for(var k in v)c.querySelector('[data-u='+k+']').textContent=v[k];setTimeout(t,30000)}}t()}})();</script>
<script src="{r}assets/js/main.js?v={b_asset('assets/js/main.js')}" defer></script>
</body>
</html>
"""
    write(path, html + body)
