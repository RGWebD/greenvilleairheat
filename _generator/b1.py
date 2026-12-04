import json, html, math
from data import *
E=html.escape
SVC={s['slug']:s for s in SERVICES}
I={ # inline icons
 'phone':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1L6.6 10.8z"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5h18v14H3zM12 13 4.5 7v1.8L12 15l7.5-6.2V7z"/></svg>',
 'snow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 2v20M4 6l16 12M20 6 4 18M9 3l3 3 3-3M9 21l3-3 3 3M2.5 9.5l4-.5-1.5-3.5M21.5 14.5l-4 .5 1.5 3.5M21.5 9.5l-4-.5 1.5-3.5M2.5 14.5l4 .5-1.5 3.5"/></svg>',
 'flame':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2s5 4.5 5 10a5 5 0 0 1-10 0c0-2.4 1.3-4 2-5 .3 1.6 1.2 2.6 2 3 0-3 1-6 1-8zm0 11c-1.2 1-2 2-2 3.2a2 2 0 0 0 4 0c0-1.2-.8-2.2-2-3.2z"/></svg>',
 'wrench':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21 7.5a5.5 5.5 0 0 1-7.3 5.2L6.4 20a2 2 0 0 1-2.8-2.8l7.3-7.3A5.5 5.5 0 0 1 17.6 3l-3 3 .9 2.5 2.5.9 3-3c0 .4 0 .7 0 1.1z"/></svg>',
 'shield':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2 4 5v6c0 5 3.4 9.7 8 11 4.6-1.3 8-6 8-11V5zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.6-4.6 1.4 1.4z"/></svg>',
 'arrowup':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 4 11h5v10h6V11h5z"/></svg>',
 'building':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 21V9l6-4v4l6-4v4l6-4v16zm4-3h2v-2H7zm4 0h2v-2h-2zm4 0h2v-2h-2zM7 14h2v-2H7zm4 0h2v-2h-2zm4 0h2v-2h-2z"/></svg>',
 'bolt':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13 2 4 14h6l-1 8 9-12h-6z"/></svg>',
 'panel':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="5" y="2.5" width="14" height="19" rx="1.5"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/></svg>',
 'check':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
 'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'fan':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 10.5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3zm.5-8.4c3.4.3 4.4 4 2.2 6.6l-1.5-1c.8-2-.3-3.5-1.7-3.6zM21.9 12.5c-.3 3.4-4 4.4-6.6 2.2l1-1.5c2 .8 3.5-.3 3.6-1.7zM11.5 21.9c-3.4-.3-4.4-4-2.2-6.6l1.5 1c-.8 2 .3 3.5 1.7 3.6zM2.1 11.5c.3-3.4 4-4.4 6.6-2.2l-1 1.5c-2-.8-3.5.3-3.6 1.7z"/></svg>',
 'star':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3 6.6 7.2.7-5.4 4.8 1.6 7.1L12 17.6 5.6 21.2l1.6-7.1L1.8 9.3 9 8.6z"/></svg>',
 'users':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zm7.5 0a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM1 20c0-3.3 3.6-6 8-6s8 2.7 8 6v1H1zm16.5-5.8c2.9.4 5.5 2.3 5.5 4.8v2h-4v-1c0-2.3-.6-4.2-1.5-5.8z"/></svg>',
 'tag':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 3h8l10 10-8 8L3 11zm4.5 6a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z"/></svg>',
}
NAVS=[("services.html","Services"),("areas.html","Service Areas"),("specials.html","Specials"),("about.html","About"),("careers.html","Careers"),("contact.html","Contact")]
ALLPAGES=["index.html","services.html"]+[s['slug']+'.html' for s in SERVICES]+["areas.html"]+[c['slug']+'.html' for c in COUNTIES.values()]+["about.html","specials.html","careers.html","contact.html"]
def ld(o): return f'<script type="application/ld+json">{json.dumps(o,ensure_ascii=False)}</script>'
BIZ_ID=BASE+"#business"
def biz_schema():
  oh=[{"@type":"OpeningHoursSpecification","dayOfWeek":d,"opens":f"{o2:02d}:00","closes":f"{c2:02d}:00"} for d,o,c,o2,c2 in HOURS]
  return {"@context":"https://schema.org","@type":["HVACBusiness","Electrician"],"@id":BIZ_ID,"name":NAME,"legalName":LEGAL,"url":BASE,"telephone":"+1-903-455-8416","email":EMAIL,
   "image":BASE+"assets/og.jpg","logo":BASE+"assets/emblem.png","slogan":TAG,
   "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
   "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"openingHoursSpecification":oh,"hasMap":GMAPS,"sameAs":[FB,GMAPS],
   "areaServed":[{"@type":"AdministrativeArea","name":n+", TX"} for n in ["Hunt County","Rockwall County","Collin County"]]+[{"@type":"City","name":a[0]+", TX"} for a in AREAS],
   "paymentAccepted":", ".join(PAY),"knowsAbout":[s['name'] for s in SERVICES],
   "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT,"bestRating":5},
   "review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":st,"bestRating":5},"reviewBody":t} for n,st,a,t in REVIEWS],
   "hasCredential":[{"@type":"EducationalOccupationalCredential","credentialCategory":"license","name":"Texas A/C contractor license "+TACL},{"@type":"EducationalOccupationalCredential","credentialCategory":"license","name":"Texas electrical contractor license "+TECL}]}
def crumbs_schema(items):
  return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+(f if f!='index.html' else '')} for i,(f,n) in enumerate(items)]}
def faq_schema(faqs):
  return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
FONTS='https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;800;900&family=Manrope:wght@400;500;600;700;800&family=Share+Tech+Mono&display=swap'
def head(file,title,desc,schema=(),abs_=False,cls=''):
  pre=f'/{REPO}/' if abs_ else ''
  url=BASE+('' if file=='index.html' else file)
  return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}assets/og.jpg">
<meta name="theme-color" content="#05271a"><link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="{pre}assets/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/styles.css">{''.join(ld(s) for s in schema)}</head><body class="{cls}">'''
def brand(pre=''):
  return f'<a class="brand" href="{pre}index.html" aria-label="{E(NAME)} home"><img src="{pre}assets/emblem.svg" alt="" width="64" height="58"><span class="bw"><b>GREENVILLE</b><i>AIR &amp; HEAT</i></span></a>'
def header(file,pre=''):
  dd=''.join(f'<a href="{pre}{s["slug"]}.html" class="ddi m-{s["mode"]}"><span class="ic">{I[s["icon"]]}</span><span><b>{E(s["name"])}</b><small>{E(s["short"])}</small></span></a>' for s in SERVICES)
  nav=f'<div class="dd"><a href="{pre}services.html"{" aria-current=page" if file in ["services.html"]+[s["slug"]+".html" for s in SERVICES] else ""}>Services</a><button class="dd-btn" aria-expanded="false" aria-controls="ddp" aria-label="Show all services"><svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="dd-panel" id="ddp">{dd}</div></div>'
  nav+=''.join(f'<a href="{pre}{f}"{" aria-current=page" if f==file else ""}>{n}</a>' for f,n in NAVS[1:])
  macc=''.join(f'<a href="{pre}{s["slug"]}.html">{E(s["name"])}</a>' for s in SERVICES)
  mn=f'<button class="acc" aria-expanded="false" aria-controls="macc">Services <span aria-hidden="true">+</span></button><div class="accp" id="macc" hidden><a href="{pre}services.html">All services</a>{macc}</div>'+''.join(f'<a href="{pre}{f}">{n}</a>' for f,n in NAVS[1:])
  return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><i></i><span class="mt">72°</span></div>
<header class="hdr"><div class="wrap">{brand(pre)}<nav class="nav" aria-label="Main">{nav}</nav>
<a class="btn call" href="tel:{TEL}">{I['phone']}<span>{PHONE}</span></a>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" hidden aria-label="Mobile">{mn}<a class="btn call" href="tel:{TEL}">{I['phone']} Call {PHONE}</a><a class="btn ghost" href="{pre}contact.html#builder">Request service</a></nav>'''
def hours_list():
  return ''.join(f'<li data-d="{i}"><span>{d}</span><span>{o} – {c}</span></li>' for i,(d,o,c,_,_) in enumerate(HOURS))
def footer(pre=''):
  sv=''.join(f'<li><a href="{pre}{s["slug"]}.html">{E(s["name"])}</a></li>' for s in SERVICES)
  pg=''.join(f'<li><a href="{pre}{f}">{n}</a></li>' for f,n in [("index.html","Home")]+NAVS)+''.join(f'<li><a href="{pre}{c["slug"]}.html">{c["name"]}</a></li>' for c in COUNTIES.values())
  return f'''<footer class="foot"><div class="fins" aria-hidden="true"></div><div class="wrap">
<div class="fc">{brand(pre)}<p class="tg">{E(TAG)}</p><p>Air conditioning, heating and electrical for homes, businesses and industry across Hunt, Rockwall and Collin Counties.</p>
<p class="nap"><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{STREET}<br>{CITY}, {REGION} {ZIP}</p><p class="lic"><span>{TACL}</span><span>{TECL}</span></p></div>
<div><h4>Services</h4><ul>{sv}</ul></div><div><h4>Pages</h4><ul>{pg}</ul></div>
<div><h4>Hours</h4><ul class="hrs">{hours_list()}</ul><p class="em">Rapid emergency service 7 days a week.</p><ul class="soc"><li><a href="{DIRS}" rel="noopener">Directions</a></li><li><a href="{GMAPS}" rel="noopener">Google</a></li><li><a href="{FB}" rel="noopener">Facebook</a></li></ul></div>
<div class="fine"><span>© {E(LEGAL)} · Greenville, Texas</span><span class="egg">Set it: type <kbd>7</kbd><kbd>2</kbd> anywhere.</span></div></div></footer>
<div class="mbar"><a class="btn call" href="tel:{TEL}">{I['phone']} Call now</a><a class="btn ghost" href="{pre}contact.html#builder">Request service</a><a class="btn sq" href="{DIRS}" rel="noopener" aria-label="Directions">{I['pin']}</a></div>
<div class="demo">Design preview by <a href="https://rgwebd.com/" rel="noopener">RGWebD</a><button aria-label="Dismiss preview note">×</button></div>
<script src="{pre}assets/script.js" defer></script></body></html>'''
def sec_h(kick,title,lead='',c=False):
  return f'<div class="sec-h{" c" if c else ""}" data-r><span class="kick"><i></i>{kick}</span><h2>{title}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'
PHOTO_CAP={"truck":"Service truck at the shop","fleet":"The fleet on TX-34","fleet2":"Trucks lined up, ready to roll","van":"Service van on a call"}
PHOTO_ALT={"truck":"Greenville Air & Heat service truck with Trane dealer graphics parked at the shop",
 "fleet":"Row of white Greenville Air & Heat service trucks in front of the brick office building",
 "fleet2":"Greenville Air & Heat trucks parked in a line outside the office",
 "van":"Greenville Air & Heat service van parked on a residential driveway"}
def vent(slides,tag,small=False,eager=True,carousel=True):
  ims=''.join(f'<img src="assets/img/{n}.webp" alt="{E(PHOTO_ALT[n])}" data-cap="{E(PHOTO_CAP[n])}" class="{"on" if k==0 else ""}" {"fetchpriority=high" if (k==0 and eager) else "loading=lazy"} decoding="async" width="1600" height="900">' for k,n in enumerate(slides))
  slats=''.join(f'<i style="--i:{k}"></i>' for k in range(9))
  ctrl=f'<div class="vctl"><button class="vp" aria-label="Previous photo">◂</button><span class="vn" aria-hidden="true">01 / {len(slides):02d}</span><button class="vx" aria-label="Next photo">▸</button></div>' if carousel and len(slides)>1 else ''
  return f'''<figure class="vent{" sm" if small else ""}"{" data-car" if carousel and len(slides)>1 else ""} role="region" aria-roledescription="carousel" aria-label="Supply vent showing real Greenville Air &amp; Heat photos">
<div class="vframe"><div class="vwin">{ims}<div class="slats" aria-hidden="true">{slats}</div><span class="vglare" aria-hidden="true"></span></div>
<span class="screw s1" aria-hidden="true"></span><span class="screw s2" aria-hidden="true"></span><span class="screw s3" aria-hidden="true"></span><span class="screw s4" aria-hidden="true"></span></div>
<figcaption class="dtag"><span class="dt-h">{E(tag)}</span><span class="dt-c" aria-live="polite">{E(PHOTO_CAP[slides[0]])}</span></figcaption>{ctrl}</figure>'''
def stars(n):
  return f'<span class="stars" role="img" aria-label="{n} out of 5 stars"><span class="sbg">★★★★★</span><span class="sfg" style="width:{n/5*100:.0f}%">★★★★★</span></span>'
def lcd_status():
  return '<span class="lcd status" data-status><i class="dot"></i><span class="st">Checking hours…</span></span>'
def cta_band(title,sub,pre=''):
  return f'''<section class="cta" aria-label="Call to action"><canvas class="air" data-air aria-hidden="true"></canvas><div class="wrap" data-r>
<div class="ctastat" aria-hidden="true"><span class="lb">INDOOR</span><span class="tmp"><b data-temp="72">88</b>°</span><span class="lb2">SETTING TO 72°</span></div>
<div class="ctac"><span class="kick"><i></i>What's it reading inside?</span><h2>{title}</h2><p>{sub}</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{I['phone']} Call {PHONE}</a><a class="btn ghost" href="{pre}contact.html#builder">Request service online</a></div></div></div></section>'''
def phero(title,crumbs,lead,slides,tag,mode='care',kick='',extra=''):
  cr=' / '.join([f'<a href="{f}">{n}</a>' for f,n in crumbs[:-1]]+[f'<span aria-current="page">{crumbs[-1][1]}</span>'])
  m=MODES[mode]
  return f'''<section class="phero m-{mode}" data-mode="{mode}"><canvas class="air" data-air aria-hidden="true"></canvas><div class="wrap">
<div class="pc"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><span class="lcd mode"><i class="dot"></i>MODE {m[0]} · SET {m[2]}°</span>{f'<span class="kick"><i></i>{kick}</span>' if kick else ''}<h1>{title}</h1><p class="lead">{lead}</p>
<div class="ctas"><a class="btn call" href="tel:{TEL}">{I['phone']} {PHONE}</a><a class="btn ghost" href="contact.html#builder">Request service</a></div>{extra}</div>
<div class="pv">{vent(slides,tag,small=True)}</div></div></section>'''
# stylized area map
def proj(lat,lng):
  x=(lng-(-96.72))/((-95.52)-(-96.72))*1000; y=(33.48-lat)/(33.48-32.80)*620
  return round(x,1),round(y,1)
def areamap(focus=None,pre=''):
  sx,sy=proj(LAT,LNG)
  rings=''.join(f'<circle cx="{sx}" cy="{sy}" r="{r}" class="rg" style="--d:{k*.6}s"/>' for k,r in enumerate([90,180,270,360]))
  pins=''; leg=''
  for k,(n,la,lo,c) in enumerate(AREAS):
    x,y=proj(la,lo); on=(focus is None or c==focus)
    anc='end' if (x>880 or n in ('Josephine','Rockwall')) else 'start'
    dx=-10 if anc=='end' else 10; dy={'Caddo Mills':-12,'Fate':4,'Rockwall':4}.get(n,4)
    pins+=f'<g class="tp c-{c}{" on" if on else " off"}" style="--k:{k}"><circle cx="{x}" cy="{y}" r="7"/><text x="{x+dx}" y="{y+dy}" text-anchor="{anc}">{E(n)}</text><text class="num" x="{x}" y="{y+3.5}" text-anchor="middle">{k+1}</text></g>'
    leg+=f'<li class="c-{c}{" off" if not on else ""}"><b>{k+1}</b>{E(n)}</li>'
  return f'''<figure class="amap" data-r><svg viewBox="0 0 1000 620" role="img" aria-label="Stylized map of the towns Greenville Air &amp; Heat serves around Greenville, Texas">
<defs><radialGradient id="amg"><stop offset="0" stop-color="#3ec5ff" stop-opacity=".35"/><stop offset="1" stop-color="#3ec5ff" stop-opacity="0"/></radialGradient></defs>
<rect width="1000" height="620" class="abg"/><g class="agrid">{''.join(f'<path d="M{i*50} 0V620"/>' for i in range(21))}{''.join(f'<path d="M0 {i*50}H1000"/>' for i in range(13))}</g>
<path class="hwy" d="M{proj(32.905,-96.62)[0]} {proj(32.905,-96.62)[1]} L{proj(32.93,-96.46)[0]} {proj(32.93,-96.46)[1]} L{proj(32.975,-96.33)[0]} {proj(32.975,-96.33)[1]} L{proj(33.067,-96.227)[0]} {proj(33.067,-96.227)[1]} L{proj(33.12,-96.11)[0]} {proj(33.12,-96.11)[1]} L{proj(33.17,-95.95)[0]} {proj(33.17,-95.95)[1]} L{proj(33.14,-95.60)[0]} {proj(33.14,-95.60)[1]}"/>
<text class="hwyl" x="{proj(33.13,-95.82)[0]}" y="{proj(33.13,-95.82)[1]-12}">I-30</text>
<circle cx="{sx}" cy="{sy}" r="360" fill="url(#amg)"/>{rings}{pins}
<g class="shop"><circle cx="{sx}" cy="{sy}" r="13"/><circle cx="{sx}" cy="{sy}" r="5" class="core"/><text x="{sx+18}" y="{sy+26}">Our shop · 2905 TX-34</text></g></svg>
<figcaption>Stylized map, approximate positions, not to scale.</figcaption><ol class="aleg">{leg}</ol></figure>'''
