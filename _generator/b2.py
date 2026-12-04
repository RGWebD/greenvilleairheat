from b1 import *
MODE_ORDER=["cool","heat","care","power"]
MODE_SVCS={"cool":["air-conditioning","repairs-replacements","ac-upgrades"],"heat":["heating","repairs-replacements"],"care":["maintenance-program","hvac"],"power":["electrical","panel-upgrades"]}
MODE_COPY={"cool":("Cooling","Repairs on all major brands, replacements, installations and heat pumps for long Texas summers."),
 "heat":("Heating","Gas, electric, 2-stage and 90 percent furnaces, heat pumps and propane, repaired, replaced or installed."),
 "care":("Maintenance & HVAC","Spring and fall precision tune-ups through the Greenville Air Advantage Program, for homes and businesses."),
 "power":("Electrical","Panel and service upgrades plus industrial, commercial and residential electrical by a Master Electrician.")}
ANG={"cool":-66,"heat":-22,"care":22,"power":66}
def dial(pre=''):
  ticks=''
  for k in range(55):
    a=-135+k*5; r1,r2=(150,166) if k%5==0 else (156,166)
    ra=math.radians(a-90)
    ticks+=f'<line x1="{200+r1*math.cos(ra):.1f}" y1="{200+r1*math.sin(ra):.1f}" x2="{200+r2*math.cos(ra):.1f}" y2="{200+r2*math.sin(ra):.1f}"{" class=mj" if k%5==0 else ""}/>'
  labels=''
  for m in MODE_ORDER:
    ra=math.radians(ANG[m]-90); labels+=f'<text x="{200+128*math.cos(ra):.1f}" y="{200+128*math.sin(ra)+4:.1f}" text-anchor="middle" class="ml ml-{m}">{MODES[m][0]}</text>'
  tabs=''.join(f'<button role="tab" id="dt-{m}" aria-controls="dp-{m}" aria-selected="{"true" if m=="cool" else "false"}" tabindex="{0 if m=="cool" else -1}" data-m="{m}" class="m-{m}"><span class="ic">{I[{"cool":"snow","heat":"flame","care":"fan","power":"bolt"}[m]]}</span><b>{MODES[m][0]}</b><small>{MODE_COPY[m][0]}</small></button>' for m in MODE_ORDER)
  panels=''
  for m in MODE_ORDER:
    links=''.join(f'<a class="dl" href="{pre}{s}.html"><span class="ic">{I[SVC[s]["icon"]]}</span><span><b>{E(SVC[s]["name"])}</b><small>{E(SVC[s]["short"])}</small></span><span class="go" aria-hidden="true">▸</span></a>' for s in MODE_SVCS[m])
    panels+=f'<div class="dpan m-{m}" role="tabpanel" id="dp-{m}" aria-labelledby="dt-{m}"{"" if m=="cool" else " hidden"}><h3>{MODE_COPY[m][0]}</h3><p>{MODE_COPY[m][1]}</p>{links}</div>'
  return f'''<div class="dialw" data-dial style="--mc:{MODES['cool'][1]}">
<div class="dial" aria-hidden="true"><svg viewBox="0 0 400 400"><defs><radialGradient id="bz" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#fdfefe"/><stop offset=".55" stop-color="#c7d3cf"/><stop offset="1" stop-color="#7d8b87"/></radialGradient>
<radialGradient id="fc" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#173b30"/><stop offset="1" stop-color="#04130e"/></radialGradient></defs>
<circle cx="200" cy="200" r="194" fill="url(#bz)"/><circle cx="200" cy="200" r="182" fill="#0a1a15"/><g class="ticks">{ticks}</g>
<path class="arc" d="M{200+158*math.cos(math.radians(-225)):.1f} {200+158*math.sin(math.radians(-225)):.1f} A158 158 0 1 1 {200+158*math.cos(math.radians(45)):.1f} {200+158*math.sin(math.radians(45)):.1f}" pathLength="100"/>
{labels}<circle cx="200" cy="200" r="104" fill="url(#fc)" stroke="#264d40" stroke-width="2"/>
<g class="knob"><circle cx="200" cy="44" r="11"/></g>
<text x="200" y="172" text-anchor="middle" class="lcdt sm" data-dl>MODE COOL</text>
<text x="200" y="232" text-anchor="middle" class="lcdt big"><tspan data-dset>68</tspan>°</text>
<text x="200" y="262" text-anchor="middle" class="lcdt sm">SET POINT</text></svg><div class="dglow"></div></div>
<div class="dside"><div class="dtabs" role="tablist" aria-label="Choose a comfort mode">{tabs}</div>{panels}<p class="dhint">Tap a mode, use the arrow keys, or drag the dial.</p></div></div>'''
GAUGES=[(50,"+","Years in the air conditioning industry",60,"lo"),(30,"+","Years in the electrical industry",40,"hi"),(7,"","Days a week of rapid emergency service",7,"lo"),(27,"","Towns on our service list",30,"hi")]
def odo(v,suf=''):
  cols=''.join(f'<span class="oc" data-d="{d}"><span>0123456789</span></span>' for d in str(v))
  return f'<span class="odo" data-v="{v}"><span class="sr">{v}{suf}</span><span aria-hidden="true" class="od">{cols}{f"<span class=osuf>{suf}</span>" if suf else ""}</span></span>'
def gauge(v,suf,label,mx,side):
  ticks=''.join(f'<line x1="100" y1="22" x2="100" y2="{32 if k%2==0 else 28}" transform="rotate({-135+k*13.5} 100 100)"/>' for k in range(21))
  return f'''<div class="gauge g-{side}" data-r style="--f:{v/mx:.3f}"><svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="94" class="gr"/><circle cx="100" cy="100" r="84" class="gf"/>
<path d="M{100+70*math.cos(math.radians(135)):.1f} {100+70*math.sin(math.radians(135)):.1f} A70 70 0 1 1 {100+70*math.cos(math.radians(45)):.1f} {100+70*math.sin(math.radians(45)):.1f}" class="gtrack" pathLength="100"/>
<path d="M{100+70*math.cos(math.radians(135)):.1f} {100+70*math.sin(math.radians(135)):.1f} A70 70 0 1 1 {100+70*math.cos(math.radians(45)):.1f} {100+70*math.sin(math.radians(45)):.1f}" class="gval" pathLength="100"/>
<g class="gt">{ticks}</g><g class="needle"><path d="M97 100 L100 34 L103 100 Z"/><circle cx="100" cy="100" r="9"/></g><text x="100" y="150" text-anchor="middle" class="gside">{"LOW" if side=="lo" else "HIGH"}</text></svg>
<div class="gv">{odo(v,suf)}</div><p>{label}</p></div>'''
def gauges(): return '<div class="gauges">'+''.join(gauge(*g) for g in GAUGES)+'</div>'
def zones(pre='',items=None):
  items=items or SERVICES; out=''
  for k,s in enumerate(items):
    out+=f'''<a class="zone m-{s["mode"]}" href="{pre}{s["slug"]}.html" data-r style="--d:{k*60}ms"><span class="zslots" aria-hidden="true"></span><span class="zno">ZONE {k+1:02d}</span><span class="ic">{I[s["icon"]]}</span><h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="zgo">Set this zone <b aria-hidden="true">▸</b></span></a>'''
  return f'<div class="zones">{out}</div>'
CHECKS=[("Family owned","Our company is a family-owned business."),("Third & fourth generation","Our technicians are third and fourth generations of working in this industry."),
 ("Licensed for A/C and electrical",f"Texas A/C contractor {TACL} and electrical contractor {TECL}."),("All major brands","We service all equipment makes and models. No job too large or too small."),
 ("Homes, businesses, industry","Residential, commercial and industrial services."),("Emergency service 7 days","Rapid emergency service 7 days a week for repairs that can't wait.")]
def syscheck():
  li=''.join(f'<li data-r style="--d:{k*90}ms"><span class="led" aria-hidden="true">{I["check"]}</span><span><b>{a}</b><small>{b}</small></span><span class="ok" aria-hidden="true">OK</span></li>' for k,(a,b) in enumerate(CHECKS))
  return f'<ul class="syscheck">{li}</ul>'
def svc_tags(reviews=REVIEWS,stars_only=STARS_ONLY):
  out=''
  for k,(n,st,age,t) in enumerate(reviews):
    out+=f'<figure class="stag" data-r><span class="hole" aria-hidden="true"></span><div class="sth"><span>SERVICE TAG</span><span>No. {k+1:03d}</span></div>{stars(st)}<blockquote class="rq">“{E(t)}”</blockquote><figcaption><b>{E(n)}</b><span>Google review · {age}</span></figcaption></figure>'
  for k,(n,st,age) in enumerate(stars_only):
    out+=f'<figure class="stag mini" data-r><span class="hole" aria-hidden="true"></span><div class="sth"><span>SERVICE TAG</span><span>No. {k+2:03d}</span></div>{stars(st)}<figcaption><b>{E(n.title() if n.isupper() else n)}</b><span>Google review · {age}</span></figcaption></figure>'
  return f'<div class="stags">{out}</div>'
LOOP=[("Compressor","Call us","Give us a call at (903) 455-8416, or send a request online. Emergency service runs 7 days a week."),
 ("Condenser","We diagnose","Our highly trained technicians quickly diagnose the problem, on all equipment makes and models."),
 ("Expansion valve","We repair or replace","We make the necessary repairs, or quote replacement equipment if it's time."),
 ("Evaporator","Comfort's back","Your comfort level is back on track. A spring and fall tune-up keeps it there.")]
def loop():
  st=''.join(f'<li class="ls ls{k}" data-ls="{k}"><span class="lnode" aria-hidden="true">{k+1}</span><span class="lpart">{a}</span><h3>{b}</h3><p>{c}</p></li>' for k,(a,b,c) in enumerate(LOOP))
  return f'''<div class="loop" data-loop><svg class="lsvg" viewBox="0 0 1000 420" preserveAspectRatio="none" aria-hidden="true"><rect x="60" y="60" width="880" height="300" rx="70" class="lbase"/><rect x="60" y="60" width="880" height="300" rx="70" class="lfill" pathLength="100"/><rect x="60" y="60" width="880" height="300" rx="70" class="lflow" /></svg><ol class="lsteps">{st}</ol></div>'''
EQUIP=["Air conditioner","Heat pump","Furnace","Thermostat","Air cleaner","Electrical panel","Not sure"]
NEEDS=["Repair","Emergency (today)","Replacement quote","New installation","Spring / fall tune-up","Advantage Program","Panel or service upgrade","Other electrical"]
def builder():
  eq=''.join(f'<label class="chip"><input type="radio" name="eq" value="{e}"{" checked" if k==0 else ""}><span>{e}</span></label>' for k,e in enumerate(EQUIP))
  nd=''.join(f'<label class="chip"><input type="checkbox" name="nd" value="{e}"{" checked" if k==0 else ""}><span>{e}</span></label>' for k,e in enumerate(NEEDS))
  tw=''.join(f'<option>{a[0]}</option>' for a in sorted(AREAS))
  return f'''<form class="builder" data-builder onsubmit="return false" aria-label="Service request builder"><div class="bcol">
<fieldset><legend><span class="bn">1</span> What system?</legend><div class="chips">{eq}</div></fieldset>
<fieldset><legend><span class="bn">2</span> What do you need?</legend><div class="chips">{nd}</div></fieldset>
<fieldset class="row"><legend><span class="bn">3</span> Where and who?</legend><label>Town<select name="town"><option value="">Choose your town</option>{tw}<option>Somewhere else</option></select></label><label>Your name<input name="nm" autocomplete="name"></label><label>Best phone<input name="ph" type="tel" autocomplete="tel"></label><label class="full">Anything we should know?<textarea name="msg" rows="3" placeholder="Brand, age of the system, what it's doing…"></textarea></label></fieldset></div>
<div class="bout"><div class="thermo" aria-hidden="true"><span class="lb">SERVICE CALL</span><span class="tv" data-bsum>Air conditioner · Repair</span><span class="lb2" data-btown>Town not set</span></div>
<a class="btn call xl" data-bmail href="mailto:{EMAIL}">{I['mail']} Email this request</a><a class="btn ghost" href="tel:{TEL}">{I['phone']} Or call {PHONE}</a><p class="small">Opens your email app with everything filled in, addressed to {EMAIL}. Emergencies: please call.</p></div></form>'''
R22=[(2004,35),(2010,65),(2015,90),(2020,99.5)]
def r22():
  tabs=''.join(f'<button role="tab" aria-selected="{"true" if k==3 else "false"}" tabindex="{0 if k==3 else -1}" data-y="{y}" data-p="{p}">{y}</button>' for k,(y,p) in enumerate(R22))
  bars=''.join(f'<div class="rbar" data-y="{y}"><span style="--p:{p}"></span><b>{y}</b><i>{p:g}% cut</i></div>' for y,p in R22)
  return f'''<div class="r22" data-r22><div class="rtop"><div><span class="kick"><i></i>R-22 phase-down</span><h3>How much R-22 is still being made?</h3><p>Pick a year. Under the Montreal Protocol, production of R-22 was capped and cut step by step.</p>
<div class="rtabs" role="tablist" aria-label="Pick a year">{tabs}</div></div>
<div class="rtank" aria-hidden="true"><div class="rfill" style="--left:.5"></div><span class="rlab">R-22</span></div><div class="rread" aria-live="polite"><b data-rleft>0.5%</b><span>of original production left by <span data-ry>2020</span></span></div></div>
<div class="rbars">{bars}</div></div>'''
def gapcard(pre=''):
  ben=''.join(f'<li>{I["check"]}<span>{E(b)}</span></li>' for b in SVC['maintenance-program']['lst'][:5])
  return f'''<div class="gapw" data-r><div class="gap" data-gap><div class="gface gfront"><div class="gtop"><img src="{pre}assets/emblem.svg" alt="" width="70" height="63"><span>MEMBER CARD</span></div><b class="gbig">GAP</b><span class="gname">Greenville Air Advantage Program</span><span class="gchip" aria-hidden="true"></span><span class="gsub">Spring + fall precision tune-up</span></div>
<div class="gface gback"><b>Member benefits</b><ul>{ben}</ul></div></div><button class="btn ghost sm" data-flip aria-pressed="false">Flip the card</button></div>'''
def coupons():
  return f'''<div class="coupons"><div class="coupon c1" data-r><span class="cpk">FALL SPECIAL</span><b class="cpp">$69.00</b><span class="cpt">Fall Tune-Up</span><span class="cpd">Valid until December 31, 2026</span><small>Mention this ad at the time of scheduling · First time customers only</small></div>
<div class="coupon c2" data-r><span class="cpk">SPECIAL ANYTIME</span><b class="cpp">10%</b><span class="cpt">Discount for senior citizens</span><span class="cpd">On service call only</span><small>Mention this ad when you call us</small></div></div>'''
def finance():
  f=''.join(f'<li>{E(x)}</li>' for x in FINANCE); p=''.join(f'<li>{E(x)}</li>' for x in PAY)
  return f'<div class="fin" data-r><div><span class="kick"><i></i>Financing available</span><ul class="fl3">{f}</ul></div><div><span class="kick"><i></i>Payment methods</span><ul class="pl">{p}</ul></div></div>'
def brands():
  return '<div class="brands">'+''.join(f'<figure data-r><img src="assets/img/{im}.webp" alt="{n} outdoor air conditioning unit" loading="lazy" width="400" height="440"><figcaption>{n}</figcaption></figure>' for n,im in BRANDS)+'</div>'
def faqs_html(faqs):
  return '<div class="faqs">'+''.join(f'<details data-r><summary>{E(q)}<span aria-hidden="true">+</span></summary><p>{E(a)}</p></details>' for q,a in faqs)+'</div>'
def homebase():
  return f'''<div class="hb" data-r><div class="hbc"><span class="kick"><i></i>Home base</span><h3>{STREET}, {CITY}, {REGION} {ZIP}</h3>{lcd_status()}<ul class="hrs">{hours_list()}</ul><p class="em">{I['clock']} Rapid emergency service 7 days a week.</p>
<div class="ctas"><a class="btn call" href="tel:{TEL}">{I['phone']} {PHONE}</a><a class="btn ghost" href="{DIRS}" rel="noopener">{I['pin']} Directions</a></div></div>
<div class="hbm"><iframe title="Map to Greenville Air &amp; Heat" loading="lazy" src="https://maps.google.com/maps?q={LAT},{LNG}&z=15&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>'''
