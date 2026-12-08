(function(){
  var root=document.documentElement.getAttribute('data-root')||'';
  var lang=document.documentElement.lang==='en'?'en':'es';

  /* Cabecera sólida al hacer scroll */
  var top=document.querySelector('.top');
  var onScroll=function(){
    if(top&&!top.classList.contains('always')) top.classList.toggle('solid',window.scrollY>40);
    document.body.classList.toggle('scrolled',window.scrollY>500);
  };
  onScroll(); window.addEventListener('scroll',onScroll,{passive:true});

  /* Menú móvil */
  var btn=document.getElementById('menuBtn'),nav=document.getElementById('nav');
  if(btn&&nav){
    var burger=btn.innerHTML,close='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M6 6l12 12M18 6 6 18"/></svg>';
    var setMenu=function(o){nav.classList.toggle('open',o);btn.setAttribute('aria-expanded',o);btn.innerHTML=o?close:burger;btn.setAttribute('aria-label',o?(lang==='en'?'Close menu':'Cerrar menú'):(lang==='en'?'Open menu':'Abrir menú'))};
    btn.addEventListener('click',function(){setMenu(!nav.classList.contains('open'))});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
    nav.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  }

  /* Portada: video de bienvenida (versión liviana en celular) */
  var hv=document.querySelector('[data-hero-video] video');
  if(hv){
    var small=window.matchMedia('(max-width:720px)').matches;
    if(small) hv.poster=hv.dataset.posterMobile;
    if(window.matchMedia('(prefers-reduced-motion:reduce)').matches){hv.removeAttribute('autoplay')}
    else{hv.src=small?hv.dataset.mobile:hv.dataset.desktop;hv.play().catch(function(){})}
  }


  /* ===== Medición Meta (píxel) + dataLayer: eventos para remarketing ===== */
  var PROJ={
    'horizontes-de-manihuales':{n:'Horizontes de Mañihuales',v:24900000,r:'Aysén'},
    'dona-cecilia':{n:'Parcelación Doña Cecilia',v:19500000,r:'Maule'},
    'rofuco-bajo':{n:'Parcelas Rofuco Bajo',v:24500000,r:'Los Ríos'},
    'don-guillermo':{n:'Parcelas Don Guillermo',v:0,r:'Aysén'}
  };
  var byName={};Object.keys(PROJ).forEach(function(k){byName[PROJ[k].n]=k});
  byName['San Clemente · Parcelación Doña Cecilia']='dona-cecilia';
  var slug=document.documentElement.getAttribute('data-proyecto')||(location.pathname.match(/\/(?:proyectos|projects)\/([a-z-]+)/)||[])[1]||'';
  if(!PROJ[slug]) slug='';
  var esLanding=!!document.documentElement.getAttribute('data-proyecto');
  var base=function(s){
    var k=s||slug,o={pagina:location.pathname,idioma:lang,tipo_pagina:esLanding?'landing':(k?'proyecto':'sitio')};
    var pr=document.documentElement.getAttribute('data-promo'); if(pr) o.promo=pr;
    if(k&&PROJ[k]){o.content_name=PROJ[k].n;o.content_ids=[k];o.content_type='product';o.content_category='Parcelas '+PROJ[k].r;o.proyecto=k;o.region=PROJ[k].r;if(PROJ[k].v){o.value=PROJ[k].v;o.currency='CLP'}}
    return o;
  };
  var ext=function(a,b){for(var k in b) if(b.hasOwnProperty(k)) a[k]=b[k]; return a};
  // std=true: evento estándar de Meta; si no, personalizado
  var px=function(ev,params,std,opts){
    params=params||{};
    try{ if(window.fbq) window.fbq(std?'track':'trackCustom',ev,params,opts||{}); }catch(e){}
    try{ (window.dataLayer=window.dataLayer||[]).push(ext({event:ev},params)); }catch(e){}
    // GA4: los eventos clave también se envían a Google Analytics (G-CN45CQPW1W)
    try{ var GA={"Lead": "generate_lead", "Contact": "contact", "Schedule": "agendar_visita", "SubmitApplication": "lead_con_simulacion", "InitiateCheckout": "simulacion_whatsapp", "CustomizeProduct": "simulador_usado", "FindLocation": "como_llegar", "ViewContent": "view_item", "Search": "search"}; if(window.gtag && (GA[ev]||/^(Clic|Ver|Formulario|Simulacion|LeadCon|Video)/.test(ev))) gtag('event',GA[ev]||ev.replace(/([a-z])([A-Z])/g,'$1_$2').toLowerCase(),{proyecto:params&&params.content_name,pagina:location.pathname,value:params&&params.value,currency:params&&params.currency}); }catch(e){}
  };
  var once={};
  var px1=function(key,ev,params,std){if(once[key])return;once[key]=1;px(ev,params,std)};
  window.pcrTrack=px;
  try{var q0=new URLSearchParams(location.search);['utm_source','utm_medium','utm_campaign','utm_content','utm_term'].forEach(function(k){if(q0.get(k)) sessionStorage.setItem('pcr_'+k,q0.get(k))})}catch(e){}

  // Ficha de proyecto o landing de campaña
  if(slug) px('ViewContent',base(),true);
  // Guías del blog y videos
  var h1=document.querySelector('h1');
  if(/\/blog\/./.test(location.pathname)){var g=h1?h1.textContent.trim():'';px('ViewContent',ext(base(),{content_name:g,content_type:'article',content_category:'Guías Patagonia'}),true);px('VerGuia',ext(base(),{guia:g}));}
  if(/\/(proyectos|projects)\/?$/.test(location.pathname)) px('VerListadoProyectos',base());
  if(/patagonia\/?$/.test(location.pathname)) px('VerPatagonia',base());
  if(/nosotros|about/.test(location.pathname)) px('VerNosotros',base());
  if(/contacto|contact/.test(location.pathname)) px('VerContacto',base());
  if(location.pathname==='/'||/^\/(en\/)?(index)?$/.test(location.pathname)) px('VerInicio',base());
  if(esLanding) px('VerLanding',base());
  // Landing de la promoción de diciembre: evento propio para el público de remarketing
  if(document.documentElement.getAttribute('data-promo')) px('VerPromoDiciembre',ext(base(),{promo:document.documentElement.getAttribute('data-promo')}));
  if(/videos/.test(location.pathname)) px('VerVideosPatagonia',base());
  if(/simulador|financing-simulator/.test(location.pathname)) px('VerSimulador',base());
  if(/gracias|thank-you/.test(location.pathname)){px('CompleteRegistration',ext(base(),{status:'consulta_enviada'}),true);px('PaginaGracias',base());}

  // Clics: WhatsApp, correo, teléfono, mapas, masterplan, redes, idioma
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a'); if(!a) return;
    var h=a.getAttribute('href')||'',cta=a.getAttribute('data-cta')||'',p=base();
    if(cta) p.cta=cta;
    var txt=(a.textContent||'').toLowerCase();
    if(/agendar|book a visit|visita/.test(txt+cta)){px('Schedule',p,true);px('AgendarVisita',p);}
    if(/simulador|financing-simulator/.test(h)) px('ClicSimulador',p);
    if(/videos/.test(h)) px('ClicVideos',p);
    if(/\/blog\//.test(h)) px('ClicGuia',p);
    if(/#formulario|#contacto/.test(h)) px('ClicIrFormulario',p);
    var lote=(cta.match(/parcela-(\d+)/)||[])[1];
    if(lote){px('AddToCart',ext(p,{lote:'Parcela '+lote,content_ids:[slug+'-'+lote]}),true);px('ElegirParcela',ext(p,{lote:'Parcela '+lote}));}
    if(/wa\.me|whatsapp\.com/.test(h)){var cid='wa-'+Date.now()+'-'+Math.random().toString(36).slice(2,8),cp=ext(p,{metodo:'whatsapp'});px('Contact',cp,true,{eventID:cid});px('ClicWhatsApp',p);capi('Contact',cid,cp,storedUd());}
    else if(/^mailto:/.test(h)){px('Contact',ext(p,{metodo:'correo'}),true);px('ClicCorreo',p);}
    else if(/^tel:/.test(h)){px('Contact',ext(p,{metodo:'telefono'}),true);px('ClicTelefono',p);}
    else if(/maps\.app\.goo\.gl|google\.[a-z.]+\/maps|maps\.google/.test(h)){px('FindLocation',p,true);px('ComoLlegar',p);}
    else if(/masterplan|helisterra|virtualplan360/i.test(h+cta)){px('VerMasterplan',p);}
    else if(/instagram\.com|facebook\.com/.test(h)){px('ClicRedSocial',ext(p,{red:/instagram/.test(h)?'instagram':'facebook'}));}
    else if(a.classList.contains('lang')){px('CambioIdioma',p);}
    else if(a.closest('.plano,.plan-wide,figure.plan')||/plano/.test(h)){px('VerPlano',p);}
    else if(a.closest('.pcard')){var m=h.match(/(?:proyectos|projects)\/([a-z-]+)/);px('ClicProyecto',base(m&&m[1]));}
  },true);

  // Filtro de proyectos
  [].forEach.call(document.querySelectorAll('.chip[data-r]'),function(c){c.addEventListener('click',function(){px('Search',ext(base(),{search_string:c.dataset.r}),true);px('FiltroProyectos',ext(base(),{filtro:c.dataset.r}))})});

  // Secciones vistas: precios, masterplan, mapa, galería, formulario
  if('IntersectionObserver' in window){
    var seen=[['.lots-table,.avail,.price-box,.pr-lots','VerPrecios'],['.pr-pay','VerFormasPago'],['.pr-faq','VerPreguntas'],['.mp-box','VerMasterplan'],['.map-box,iframe[src*="maps"]','VerMapa'],['.gallery','VerGaleria'],['form.lead-form','VerFormulario']];
    seen.forEach(function(s){
      var el=document.querySelector(s[0]); if(!el) return;
      var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){px1('sec-'+s[1],s[1],base());o.disconnect()}})},{threshold:0.35});
      o.observe(el);
    });
  }

  [].forEach.call(document.querySelectorAll('.pr-faq details'),function(d){d.addEventListener('toggle',function(){if(d.open) px('AbrirPregunta',ext(base(),{pregunta:(d.querySelector('summary')||{}).textContent}))})});

  // Profundidad de scroll y tiempo de lectura activa
  var marks=[25,50,75,90];
  window.addEventListener('scroll',function(){
    var d=document.documentElement,pct=(window.scrollY+window.innerHeight)/d.scrollHeight*100;
    marks.forEach(function(m){if(pct>=m) px1('sc'+m,'Scroll'+m,base())});
  },{passive:true});
  var active=0,tick=setInterval(function(){
    if(document.hidden) return; active+=5;
    if(active===30) px('Tiempo30s',base());
    if(active===90){px('Tiempo90s',base());px('VisitanteComprometido',base());}
    if(active===180){px('Tiempo3min',base());clearInterval(tick);}
  },5000);

  // Videos (no cuenta el video de fondo de la portada)
  [].forEach.call(document.querySelectorAll('video'),function(v){
    if(v.closest('[data-hero-video]')) return;
    var name=(v.getAttribute('src')||v.currentSrc||'').split('/').pop();
    v.addEventListener('play',function(){px1('vp'+name,'VideoReproducido',ext(base(),{video:name}))});
    v.addEventListener('timeupdate',function(){
      if(!v.duration) return; var r=v.currentTime/v.duration;
      if(r>=0.5) px1('v50'+name,'Video50',ext(base(),{video:name}));
      if(r>=0.95) px1('v95'+name,'VideoCompleto',ext(base(),{video:name}));
    });
  });

  // Formulario: inicio (para recuperar abandonos)
  [].forEach.call(document.querySelectorAll('form.lead-form'),function(f){
    f.addEventListener('focusin',function(){
      var s=f.querySelector('select[name=proyecto]');
      px1('fi','FormularioIniciado',base(byName[s&&s.value]||slug));
    });
  });

  /* Filtro de proyectos por región */
  [].forEach.call(document.querySelectorAll('.chip[data-r]'),function(c){
    c.addEventListener('click',function(){
      [].forEach.call(document.querySelectorAll('.chip[data-r]'),function(x){x.classList.toggle('on',x===c)});
      [].forEach.call(document.querySelectorAll('.pcard[data-r]'),function(k){k.hidden=!(c.dataset.r==='all'||k.dataset.r===c.dataset.r)});
    });
  });

  /* Aparición suave */
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    [].forEach.call(document.querySelectorAll('.reveal'),function(el){io.observe(el)});
  }else{[].forEach.call(document.querySelectorAll('.reveal'),function(el){el.classList.add('in')})}

  /* Proyecto preseleccionado desde un enlace (?proyecto=...) */
  var sel=document.querySelector('select[name="proyecto"]'),q=new URLSearchParams(location.search).get('proyecto');
  if(sel&&q){[].forEach.call(sel.options,function(o){if(o.value===q)sel.value=q})}


  /* Simulador de crédito directo: condiciones y precios por proyecto (data-config) */
  var sim=document.getElementById('sim');
  if(sim){
    var cfg=JSON.parse(sim.dataset.config||'{}');
    var money=function(n){return '$'+Math.round(n).toLocaleString('es-CL')};
    var projEl=document.getElementById('simProject'),lotEl=document.getElementById('simLot'),plansEl=document.getElementById('simPlans');
    var qp=new URLSearchParams(location.search).get('proyecto');
    if(qp){[].forEach.call(projEl.options,function(o){if(o.value===qp)projEl.value=qp})}
    var t=lang==='en'
      ?{down:'down',inst:'instalments',mo:'/mo',msg:'Hello, I simulated direct financing for {p}, {l}: price {t}, {pct}% down ({pie}) and {n} instalments of about {c}. Could you confirm availability?'}
      :{down:'de pie',inst:'cuotas',mo:'/mes',msg:'Hola, simulé el crédito directo para {p}, {l}: precio {t}, {pct}% de pie ({pie}) y {n} cuotas de aprox. {c}. ¿Me confirman disponibilidad?'};
    var fillProject=function(){
      var c=cfg[projEl.value]||{plans:[],lots:[]};
      lotEl.innerHTML=c.lots.map(function(l,i){return '<option value="'+i+'">'+l[0]+' · '+money(l[1])+'</option>'}).join('');
      plansEl.innerHTML=c.plans.map(function(pl,i){return '<label class="plan"><input type="radio" name="plan" value="'+pl[0]+'-'+pl[1]+'"'+(i===0?' checked':'')+'><span class="plan-in"><b>'+pl[0]+'% '+t.down+'</b><span>'+pl[1]+' '+t.inst+'</span><em data-cuota="'+pl[0]+'-'+pl[1]+'">—</em></span></label>'}).join('');
      [].forEach.call(plansEl.querySelectorAll('input'),function(r){r.addEventListener('change',calc)});
      calc();
    };
    var calc=function(){
      var c=cfg[projEl.value]; if(!c||!c.lots.length) return;
      var lot=c.lots[+lotEl.value||0],price=lot[1];
      document.getElementById('simLotPrice').textContent=money(price);
      // Proyectos con precio de lista y beneficio al contado (San Clemente): se muestran por separado
      var conLista=!!c.list,box=document.getElementById('simPrices');
      if(box){box.hidden=!conLista;document.getElementById('simPriceRow').hidden=conLista;
        if(conLista){document.getElementById('simList').textContent=money(c.list);document.getElementById('simDiscount').textContent='−'+money(c.discount||0);document.getElementById('simCash').textContent=money(c.list-(c.discount||0));}}
      var lbl=document.getElementById('simTotalLbl'); if(lbl) lbl.textContent=conLista?lbl.dataset.base:lbl.dataset.price;
      var nota=document.getElementById('simNote'); if(nota){nota.hidden=!c.note;nota.textContent=c.note||'';}
      [].forEach.call(plansEl.querySelectorAll('[data-cuota]'),function(el){var k=el.dataset.cuota.split('-');el.textContent=money(price*(1-k[0]/100)/k[1])+t.mo});
      var sel=(plansEl.querySelector('input:checked')||{value:c.plans[0].join('-')}).value.split('-'),pct=+sel[0],n=+sel[1];
      var pie=price*pct/100,saldo=price-pie,cuota=saldo/n;
      document.getElementById('simCuota').textContent=money(cuota);
      document.getElementById('simPlan').textContent=n+' '+t.inst+' · '+pct+'% '+t.down;
      document.getElementById('simTotal').textContent=money(price);
      document.getElementById('simPie').textContent=money(pie);
      document.getElementById('simSaldo').textContent=money(saldo);
      var txt=t.msg.replace('{p}',projEl.value).replace('{l}',lot[0]).replace('{t}',money(price)).replace('{pct}',pct).replace('{pie}',money(pie)).replace('{n}',n).replace('{c}',money(cuota));
      document.getElementById('simWa').href='https://wa.me/56978893044?text='+encodeURIComponent(txt);
      var hid=document.querySelector('form.lead-form input[name=simulacion]'); if(hid) hid.value=txt;
    };
    var simUsed=function(){px1('sim','CustomizeProduct',base(byName[projEl.value]),true);px1('sim2','SimuladorUsado',ext(base(byName[projEl.value]),{lote:lotEl.options[lotEl.selectedIndex]&&lotEl.options[lotEl.selectedIndex].text}))};
    projEl.addEventListener('change',fillProject);
    lotEl.addEventListener('change',calc);
    sim.addEventListener('change',simUsed);
    var simWa=document.getElementById('simWa');
    if(simWa) simWa.addEventListener('click',function(){px('InitiateCheckout',ext(base(byName[projEl.value]),{metodo:'credito_directo'}),true);px('SimulacionWhatsApp',ext(base(byName[projEl.value]),{lote:lotEl.options[lotEl.selectedIndex]&&lotEl.options[lotEl.selectedIndex].text}))});
    fillProject();
  }


/* Copia de cada lead a la planilla de Google (tablero mkt.*). Vacío = desactivado. */
var LEADS_URL='';
function leadCopy(o){
  if(!LEADS_URL) return;
  try{
    o.pagina=location.pathname; o.referrer=(document.referrer||'').slice(0,300);
    o.dispositivo=/Mobi|Android|iPhone/i.test(navigator.userAgent)?'movil':'escritorio';
    var qs=new URLSearchParams(location.search);
    ['utm_source','utm_medium','utm_campaign','utm_content'].forEach(function(k){
      var v=qs.get(k); try{ v=v||sessionStorage.getItem('lead_'+k); if(qs.get(k)) sessionStorage.setItem('lead_'+k,qs.get(k)); }catch(e){}
      if(v && !o[k]) o[k]=v;
    });
    fetch(LEADS_URL,{method:'POST',mode:'no-cors',keepalive:true,headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(o)}).catch(function(){});
  }catch(e){}
}

  /* Coincidencia avanzada de Meta: datos del formulario normalizados y cifrados (SHA-256) en el navegador.
     Se guardan cifrados para que los eventos siguientes del mismo visitante también los lleven. */
  var PIXEL='1640915587448122', CAPI_URL='https://mkt.parcelasconrio.cl/capi';
  var sha=function(v){return crypto.subtle.digest('SHA-256',new TextEncoder().encode(v)).then(function(b){return Array.prototype.map.call(new Uint8Array(b),function(x){return ('0'+x.toString(16)).slice(-2)}).join('')})};
  var plain=function(v){return String(v||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z]/g,'')};
  var matchData=function(fd){
    var raw={},n=String(fd.get('nombre')||'').trim().split(/\s+/);
    var em=String(fd.get('email')||'').trim().toLowerCase(); if(/@/.test(em)) raw.em=em;
    var ph=String(fd.get('telefono')||'').replace(/\D/g,''); if(ph.length===9&&ph[0]==='9') ph='56'+ph; else if(ph.length===8) ph='569'+ph; if(ph.length>=10) raw.ph=ph;
    if(plain(n[0])) raw.fn=plain(n[0]); if(n.length>1&&plain(n[n.length-1])) raw.ln=plain(n[n.length-1]);
    if(plain(fd.get('ciudad'))) raw.ct=plain(fd.get('ciudad'));
    raw.country='cl';
    var ks=Object.keys(raw);
    return Promise.all(ks.map(function(k){return sha(raw[k])})).then(function(h){
      var ud={};ks.forEach(function(k,i){ud[k]=h[i]});
      try{ud.external_id=localStorage.getItem('pcr_xid')||undefined;localStorage.setItem('pcr_ud',JSON.stringify(ud))}catch(e){}
      try{ if(window.fbq) fbq('init',PIXEL,ud); }catch(e){}
      return ud;
    });
  };
  var storedUd=function(){var u={};try{u=JSON.parse(localStorage.getItem('pcr_ud')||'{}');u.external_id=u.external_id||localStorage.getItem('pcr_xid')||undefined}catch(e){}return u};
  var cookie=function(k){var m=document.cookie.match(new RegExp('(?:^|; )'+k+'=([^;]*)'));return m?m[1]:''};
  // Copia del evento a la API de Conversiones (servidor). Meta descarta el duplicado por event_id.
  var capi=function(ev,id,params,ud){
    try{
      var u={};for(var k in ud) if(ud[k]) u[k]=ud[k];
      if(cookie('_fbp')) u.fbp=cookie('_fbp'); if(cookie('_fbc')) u.fbc=cookie('_fbc');
      var body=JSON.stringify({event_name:ev,event_id:id,event_source_url:location.href,user_data:u,
        custom_data:{content_name:params.content_name,content_ids:params.content_ids,value:params.value,currency:params.currency}});
      if(navigator.sendBeacon) navigator.sendBeacon(CAPI_URL,new Blob([body],{type:'text/plain'}));
      else fetch(CAPI_URL,{method:'POST',mode:'no-cors',keepalive:true,headers:{'Content-Type':'text/plain'},body:body}).catch(function(){});
    }catch(e){}
  };

  /* WhatsApp en landings: antes de abrir WhatsApp se pide el celular (el navegador lo autocompleta).
     Cada contacto lleva un código de referencia en el mensaje, se registra en el tablero (mkt.parcelasconrio.cl/wa)
     y llega por correo al equipo con el número completo. */
  if(esLanding){
    var WA_LOG='https://mkt.parcelasconrio.cl/wa';
    var st=document.createElement('style');
    st.textContent='.wa-gate{position:fixed;inset:0;z-index:999;background:rgba(15,22,40,.62);display:flex;align-items:flex-end;justify-content:center;padding:16px}@media(min-width:640px){.wa-gate{align-items:center}}.wa-gate[hidden]{display:none}.wa-box{background:#fff;color:#1d2433;border-radius:20px;padding:24px;width:min(420px,100%);box-shadow:0 20px 60px rgba(0,0,0,.35);font-size:1rem}.wa-box h3{margin:0 0 6px;font-size:1.3rem}.wa-box p{margin:0 0 14px;color:#5f6b78;font-size:.92rem}.wa-box input{width:100%;box-sizing:border-box;font-size:1.15rem;padding:14px;border:1.5px solid #cfd6de;border-radius:12px;margin-bottom:12px}.wa-box .go{width:100%;justify-content:center;font-size:1.05rem}.wa-box .skip{display:block;margin:12px auto 0;background:none;border:0;color:#5f6b78;text-decoration:underline;font-size:.85rem;cursor:pointer}.wa-box .x{float:right;background:none;border:0;font-size:1.5rem;line-height:1;cursor:pointer;color:#5f6b78}.wa-box small{display:block;color:#8a929c;font-size:.75rem;margin-top:10px}';
    document.head.appendChild(st);
    var gate=document.createElement('div'); gate.className='wa-gate'; gate.hidden=true;
    gate.innerHTML='<form class="wa-box" novalidate><button type="button" class="x" aria-label="Cerrar">×</button><h3>Te abrimos WhatsApp</h3><p>Confirma tu celular para que un asesor te responda por WhatsApp.</p><label for="waTel" style="font-weight:700;font-size:.85rem">Tu WhatsApp</label><input id="waTel" name="telefono" type="tel" inputmode="tel" autocomplete="tel" placeholder="+56 9 1234 5678" required><button class="btn btn-sun go" type="submit">'+((document.querySelector('a[href*="wa.me"] svg')||{}).outerHTML||'')+'Abrir WhatsApp</button><button type="button" class="skip">Prefiero escribir sin dejar mi número</button><small>Usamos tu número solo para responder tu consulta. <a href="'+root+'privacidad" target="_blank" rel="noopener">Privacidad</a></small></form>';
    document.body.appendChild(gate);
    var gf=gate.querySelector('form'),gi=gate.querySelector('#waTel'),pending=null;
    try{var t0=localStorage.getItem('pcr_tel'); if(t0) gi.value=t0;}catch(e){}
    var utm=function(k){var q=new URLSearchParams(location.search).get(k);try{q=q||sessionStorage.getItem('pcr_'+k)}catch(e){}return q||''};
    var refCode=function(){var c='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',r='';for(var i=0;i<5;i++)r+=c[Math.floor(Math.random()*c.length)];return 'PCR-'+r};
    var go=function(tel){
      if(!pending) return;
      var ref=refCode(),u=new URL(pending.href),txt=(u.searchParams.get('text')||'Hola, quiero información');
      u.searchParams.set('text',txt+'\n\n(Ref. '+ref+')');
      window.open(u.toString(),'_blank','noopener');
      gate.hidden=true;
      var lote=(pending.cta.match(/parcela-(\d+)/)||[])[1]||'';
      var rec={ref:ref,tel:tel,pagina:location.pathname,proyecto:slug,lote:lote,cta:pending.cta,promo:document.documentElement.getAttribute('data-promo')||'',
        utm_source:utm('utm_source'),utm_campaign:utm('utm_campaign'),utm_content:utm('utm_content')};
      try{navigator.sendBeacon(WA_LOG,new Blob([JSON.stringify(rec)],{type:'text/plain'}))}catch(e){}
      var p=ext(base(),{cta:pending.cta,ref:ref,con_telefono:tel?'si':'no'});
      if(tel){
        try{localStorage.setItem('pcr_tel',tel)}catch(e){}
        var fd=new FormData(); fd.set('telefono',tel);
        matchData(fd).then(function(ud){var eid='waLead-'+Date.now();px('Lead',ext(p,{metodo:'whatsapp'}),true,{eventID:eid});capi('Lead',eid,p,ud);},function(){});
        px('WhatsAppConTelefono',p);
        var m=new FormData();
        m.set('_subject','WhatsApp desde landing · '+ref+' · '+(PROJ[slug]?PROJ[slug].n:slug));
        m.set('_template','table'); m.set('_captcha','false');
        m.set('telefono','+'+tel.replace(/\D/g,'').replace(/^(9\d{8})$/,'56$1')); m.set('referencia',ref);
        m.set('mensaje_whatsapp',txt); m.set('pagina',location.pathname); m.set('proyecto',PROJ[slug]?PROJ[slug].n:slug);
        if(lote) m.set('lote','Parcela '+lote);
        ['utm_source','utm_campaign','utm_content'].forEach(function(k){if(utm(k)) m.set(k,utm(k))});
        m.set('fecha',new Date().toLocaleString('es-CL'));
        m.set('_cc','parcelasconrio@gmail.com');
        fetch('https://formsubmit.co/ajax/aorrego@challatin.cl',{method:'POST',headers:{Accept:'application/json'},body:m,keepalive:true}).catch(function(){});
      } else px('WhatsAppSinTelefono',p);
      pending=null;
    };
    gf.addEventListener('submit',function(e){
      e.preventDefault();
      var d=gi.value.replace(/\D/g,'');
      if(d.length===9&&d[0]==='9') d='56'+d;
      if(d.length<10||d.length>15){gi.setCustomValidity('Escribe tu celular con código, por ejemplo +56 9 1234 5678');gi.reportValidity();return;}
      gi.setCustomValidity(''); go(d);
    });
    gi.addEventListener('input',function(){gi.setCustomValidity('')});
    gate.querySelector('.skip').addEventListener('click',function(){go('')});
    gate.querySelector('.x').addEventListener('click',function(){gate.hidden=true;pending=null});
    gate.addEventListener('click',function(e){if(e.target===gate){gate.hidden=true;pending=null}});
    document.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('a'); if(!a||gate.contains(a)) return;
      var h=a.getAttribute('href')||''; if(!/wa\.me|api\.whatsapp\.com/.test(h)) return;
      e.preventDefault(); pending={href:a.href,cta:a.getAttribute('data-cta')||''};
      gate.hidden=false; px('VerPasoWhatsApp',ext(base(),{cta:pending.cta}));
      setTimeout(function(){gi.focus()},60);
    });
  }

  /* Recorrido de la visita en landings: secciones a las que llega, dónde estaba al salir, tiempo activo y acciones.
     Se envía al salir (una sola fila por visita, se sobrescribe) a mkt.parcelasconrio.cl/visita. Sin datos personales. */
  if(esLanding && navigator.sendBeacon){
    var VIS_LOG='https://mkt.parcelasconrio.cl/visita';
    var secs=[].slice.call(document.querySelectorAll('main section, body > section')).filter(function(x,i,a){return a.indexOf(x)===i&&!x.closest('.wa-gate')});
    var labs=secs.map(function(x,i){if(i===0||x.classList.contains('lp-hero'))return 'Portada';var h=x.querySelector('h2,h3');var t=h?h.textContent.replace(/\s+/g,' ').trim():(x.className||'Sección');return t.slice(0,38).replace(/\|/g,'/')});
    var vid=Date.now().toString(36)+Math.random().toString(36).slice(2,7),vts=new Date().toISOString(),deep=0,cur=0,maxSc=0,vAct=0,acc={},sent=0,lastSig='';
    var vu=function(k){var q=new URLSearchParams(location.search).get(k);return q||''};
    var curSec=function(){var mid=window.innerHeight*0.45,c=0;secs.forEach(function(x,i){if(x.getBoundingClientRect().top<=mid)c=i});return c};
    var upd=function(){cur=curSec();if(cur>deep)deep=cur;var d=document.documentElement;var pc=Math.round((window.scrollY+window.innerHeight)/d.scrollHeight*100);if(pc>maxSc)maxSc=Math.min(100,pc)};
    upd(); window.addEventListener('scroll',upd,{passive:true});
    setInterval(function(){if(!document.hidden&&vAct<1800)vAct+=2},2000);
    document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a,button');if(!a)return;var h=a.getAttribute('href')||'';
      if(/wa\.me|whatsapp\.com/.test(h))acc.w=1;var c=a.getAttribute('data-cta')||'';if(/parcela-\d/.test(c))acc.p=1;if(a.classList.contains('skip'))acc.s=1;},true);
    document.addEventListener('submit',function(e){var f=e.target;if(f.classList.contains('lead-form'))acc.f=1;if(f.classList.contains('wa-box')){var i=f.querySelector('input');if(i&&i.value.replace(/\D/g,'').length>=8)acc.t=1}},true);
    document.addEventListener('toggle',function(e){if(e.target.open)acc.q=1},true);
    var vSend=function(){upd();var rec={v:vid,ts:vts,pag:location.pathname,proy:slug,promo:document.documentElement.getAttribute('data-promo')||'',
        src:vu('utm_source'),camp:vu('utm_campaign'),cont:vu('utm_content'),dev:window.innerWidth<760?'m':'d',
        t:vAct,sc:maxSc,deep:deep,ult:cur,lab:labs.join('|'),acc:Object.keys(acc).sort().join('')};
      var sig=[rec.t,rec.sc,rec.deep,rec.ult,rec.acc].join(',');if(sig===lastSig||sent>=4)return;lastSig=sig;sent++;
      try{navigator.sendBeacon(VIS_LOG,new Blob([JSON.stringify(rec)],{type:'text/plain'}))}catch(e){}};
    document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')vSend()});
    window.addEventListener('pagehide',vSend);
  }

  /* Formulario: correo por FormSubmit. Contacto obligatorio; promociones opcional (se informa "no"). */
  [].forEach.call(document.querySelectorAll('form.lead-form'),function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      if(!f.reportValidity()) return;
      var b=f.querySelector('button[type=submit]'),st=f.querySelector('.form-status'),label=b.textContent;
      b.disabled=true; b.textContent=lang==='en'?'Sending…':'Enviando…';
      var fd=new FormData(f);
      if(!fd.has('consentimiento_promociones')) fd.set('consentimiento_promociones','no');
      fd.set('fecha_envio',new Date().toLocaleString('es-CL'));
      fd.set('pagina',location.pathname);
      fd.set('_cc','parcelasconrio@gmail.com');
      // Origen de la visita (UTM de los anuncios) para saber qué campaña generó el contacto
      var qs=new URLSearchParams(location.search);
      ['utm_source','utm_medium','utm_campaign','utm_content','utm_term'].forEach(function(k){var v=qs.get(k);try{v=v||sessionStorage.getItem('pcr_'+k)}catch(e){}if(v) fd.set(k,v)});
      leadCopy({sitio:'parcelasconrio',formulario:(f.getAttribute('data-form')||f.id||'contacto'),nombre:fd.get('nombre'),email:fd.get('email'),telefono:fd.get('telefono'),
        proyecto_o_linea:fd.get('proyecto')||slug,comuna:fd.get('ciudad'),mensaje:fd.get('mensaje'),simulacion:fd.get('simulacion'),acepta_publicidad:fd.get('consentimiento_promociones'),
        utm_source:fd.get('utm_source'),utm_medium:fd.get('utm_medium'),utm_campaign:fd.get('utm_campaign'),utm_content:fd.get('utm_content'),_honey:fd.get('_honey')});
      fetch('https://formsubmit.co/ajax/aorrego@challatin.cl',{method:'POST',headers:{Accept:'application/json'},body:fd})
        .then(function(r){return r.json()})
        .then(function(j){
          if(String(j.success)!=='true') throw new Error(j.message||'error');
          var ps=f.querySelector('select[name=proyecto]'),pk=byName[ps&&ps.value]||slug,lp=base(pk),eid='lead-'+Date.now()+'-'+Math.random().toString(36).slice(2,8);
          lp.promociones=fd.get('consentimiento_promociones');
          var sid=eid.replace('lead-','sub-');
          var fire=function(ud){
            px('Lead',lp,true,{eventID:eid});
            px('FormularioEnviado',lp);
            if(fd.get('simulacion')){px('SubmitApplication',lp,true,{eventID:sid});px('LeadConSimulacion',lp);}
            capi('Lead',eid,lp,ud);
            if(fd.get('simulacion')) capi('SubmitApplication',sid,lp,ud);
          };
          matchData(fd).then(fire,function(){fire({})});
          if(fd.get('consentimiento_promociones')==='si') px('AceptaPromociones',lp);
          var next=f.getAttribute('data-next')||(root+(lang==='en'?'en/thank-you':'gracias'));
          setTimeout(function(){location.href=next},600);
        })
        .catch(function(){
          px('FormularioError',base());
          b.disabled=false; b.textContent=label;
          if(st) st.innerHTML=lang==='en'
            ?'We could not send your message. Please write to us on <a href="https://wa.me/56978893044" target="_blank" rel="noopener">WhatsApp</a>.'
            :'No pudimos enviar tu mensaje. Escríbenos por <a href="https://wa.me/56978893044" target="_blank" rel="noopener">WhatsApp</a>.';
        });
    });
  });
})();
