from b2 import *
def miles(la,lo):
  R=3958.8; p1,p2=math.radians(LAT),math.radians(la); dp=p2-p1; dl=math.radians(lo-LNG)
  a=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2; return 2*R*math.asin(math.sqrt(a))
def page(file,title,desc,body,schema=(),cls=''):
  return head(file,title,desc,schema,cls=cls)+header(file)+f'<main id="main">{body}</main>'+footer()
def home():
  boot='''<div class="boot" hidden aria-hidden="true"><div class="bt"><div class="btface"><span class="btl">SYSTEM</span><span class="btn2"><b data-bt>--</b>°</span><span class="btl2">GREENVILLE AIR &amp; HEAT</span></div><span class="btring"></span></div><span class="bskip">Click or press any key to skip</span></div>'''
  hero=f'''<section class="hero m-cool" data-mode="cool"><canvas class="air" data-air aria-hidden="true"></canvas><div class="frost" aria-hidden="true"></div><div class="wrap">
<div class="hc"><span class="kick"><i></i>{E(TAG)}</span>
<h1><span class="sr">Greenville Air &amp; Heat: air conditioning, heating and electrical in Greenville, Texas</span><span aria-hidden="true" class="h1v"><span class="w1">Cool summers.</span><span class="w2">Warm winters.</span></span></h1>
<p class="lead">Air conditioning, heating and electrical work for Greenville and North Texas. Repairs on all major brands, new systems, tune-ups and panel upgrades from a family-owned, licensed team on TX-34.</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{I['phone']} Call {PHONE}</a><a class="btn ghost xl" href="contact.html#builder">Request service</a></div>
<div class="lcdrow">{lcd_status()}<span class="lcd"><i class="dot g"></i>{TACL}</span><span class="lcd"><i class="dot y"></i>{TECL}</span></div></div>
<div class="hv">{vent(["fleet","truck","fleet2","van"],"SUPPLY 01 · GREENVILLE, TX")}</div></div></section>'''
  fins=' · '.join(["Air conditioning","Heating","Heat pumps","Gas furnaces","2-stage furnaces","90 percent furnaces","Propane","Thermostats","Air cleaners","Panel upgrades","Service upgrades","Goodman","Trane","Rheem","Residential","Commercial","Industrial"])
  marq=f'<div class="finband" aria-hidden="true"><div class="ftrack"><span>{fins} · </span><span>{fins} · </span></div></div>'
  b=boot+hero+marq
  b+=f'<section class="sec dialsec" id="modes"><div class="wrap">{sec_h("Choose your mode","What can we set for you?","Turn the dial. Every mode is a part of the business, from cooling to full electrical work.")}{dial()}</div></section>'
  b+=f'<section class="sec zsec"><div class="wrap">{sec_h("Pick a zone","Eight services, one phone call","Each zone has its own page with the details.")}{zones()}<p class="center"><a class="btn ghost" href="services.html">See all services</a></p></div></section>'
  b+=f'''<section class="sec why"><div class="wrap"><div class="why-g"><div>{sec_h("System check","Why North Texas calls us","There is only one way to do a job correctly, and that's with efficiency, affordability and reliability you can count on.")}{syscheck()}</div>
<div class="gwrap">{sec_h("Gauge readings","The numbers behind the trucks")}{gauges()}</div></div></div></section>'''
  b+=f'<section class="sec loopsec"><div class="wrap">{sec_h("The refrigerant loop","How a service call goes","Same loop every time, from the first ring to cool air.",c=True)}{loop()}</div></section>'
  b+=f'''<section class="sec spec"><div class="wrap"><div class="spec-g"><div>{sec_h("Savings on the thermostat","Specials running now","We offer specials throughout the year. This day and time every little bit of savings can help.")}<p><a class="btn ghost" href="specials.html">Specials &amp; financing</a></p></div>{coupons()}</div>{finance()}</div></section>'''
  b+=f'''<section class="sec revs"><div class="wrap"><div class="rev-g"><div>{sec_h("Service tags","What customers say")}<p class="rsum"><b>{RATING:.1f}</b>{stars(RATING)}<span>{RCOUNT} Google reviews</span></p><p><a class="btn ghost sm" href="{GMAPS}" rel="noopener">Read them on Google</a></p></div>{svc_tags()}</div></div></section>'''
  chips=''.join(f'<a href="areas.html" class="tchip">{a}</a>' for a in AREA_LIST_25)
  b+=f'''<section class="sec areas-t"><div class="wrap"><div class="at-g"><div>{sec_h("Ductwork map","Hunt, Rockwall &amp; Collin Counties","We cover large areas of Hunt, Collin and Rockwall Counties, plus a few towns beyond.")}<div class="tchips">{chips}</div><p><a class="btn ghost" href="areas.html">See the service map</a></p></div>{homebase()}</div></div></section>'''
  b+=cta_band("Too hot? Too cold? Call the crew on TX-34.","Give us a call and we will be there promptly to get your comfort level back on track.")
  sch=[biz_schema(),{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}]
  return page('index.html',"Greenville Air & Heat | A/C, Heating & Electrical in Greenville, TX","Family-owned air conditioning, heating and electrical contractor in Greenville, TX. Repairs on all major brands, new systems, tune-ups and panel upgrades. Call (903) 455-8416.",b,sch,cls='home')
def services():
  groups=''
  for m in MODE_ORDER:
    items=[SVC[s] for s in MODE_SVCS[m] if not (m=='heat' and s=='repairs-replacements')]
    groups+=f'<div class="sgrp m-{m}"><h2 class="gh"><span class="lcd mode"><i class="dot"></i>MODE {MODES[m][0]}</span>{MODE_COPY[m][0]}</h2><p class="lead">{MODE_COPY[m][1]}</p>{zones(items=items)}</div>'
  b=phero("Services","" and [] or [("index.html","Home"),("services.html","Services")],"We specialize in air conditioning, heating and electrical work, for commercial and residential customers all around Hunt, Collin and Rockwall Counties.",["fleet","truck"],"ALL ZONES","care",kick="Every zone")
  b+=f'<section class="sec"><div class="wrap">{sec_h("Choose your mode","Turn the dial")}{dial()}</div></section>'
  b+=f'<section class="sec"><div class="wrap">{groups}</div></section>'
  b+=f'<section class="sec loopsec"><div class="wrap">{sec_h("The refrigerant loop","How a service call goes","",c=True)}{loop()}</div></section>'
  b+=cta_band("Not sure which zone you need?","Give us a call and let us come out and inspect your unit. For quality you can count on, call Greenville Air & Heat.")
  sch=[crumbs_schema([("index.html","Home"),("services.html","Services")]),{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+s['slug']+'.html',"name":s['name']} for i,s in enumerate(SERVICES)]}]
  return page('services.html',"HVAC & Electrical Services | Greenville Air & Heat, Greenville TX","Air conditioning, heating, repairs and replacements, the Greenville Air Advantage maintenance program, A/C upgrades, commercial HVAC, electrical and panel upgrades in Greenville, TX.",b,sch)
def breakers(lst):
  return '<div class="bpanel" data-r><div class="bph" aria-hidden="true"><span>MAIN</span><span class="bmain"></span></div><ul>'+''.join(f'<li style="--d:{k*160}ms"><span class="brk" aria-hidden="true"><i></i></span><span>{E(x)}</span></li>' for k,x in enumerate(lst))+'</ul></div>'
def svc_page(s):
  idx=SERVICES.index(s); f=s['slug']+'.html'
  cr=[("index.html","Home"),("services.html","Services"),(f,s['name'])]
  b=phero(E(s['name']),cr,E(s['lead']),[s['photo']],s['tag'],s['mode'],kick=f"Zone {idx+1:02d}")
  body=''.join(f'<p>{E(p)}</p>' for p in s['body'])
  lst=breakers(s['lst']) if s['mode']=='power' else '<ul class="lcdlist">'+''.join(f'<li>{I["check"]}<span>{E(x)}</span></li>' for x in s['lst'])+'</ul>'
  b+=f'''<section class="sec"><div class="wrap"><div class="sv-g"><div class="sv-b" data-r><span class="kick"><i></i>{E(s["tag"])}</span><h2>{E(s["name"])} in Greenville &amp; North Texas</h2>{body}</div>
<aside class="sv-a" data-r><div class="card vslot"><h3>{E(s["lt"])}</h3>{lst}<a class="btn call" href="tel:{TEL}">{I['phone']} {PHONE}</a><a class="btn ghost" href="contact.html?need={E(s["slug"])}#builder">Request this service</a></div></aside></div></div></section>'''
  if s['slug']=='maintenance-program':
    b+=f'<section class="sec alt"><div class="wrap"><div class="gp-g"><div>{sec_h("Your member card","The Greenville Air Advantage Program","Give us a call to find out more. Our maintenance program includes a spring and fall precision tune-up at an affordable rate.")}<p class="big94"><b>94%</b> of all emergency breakdowns occur on non-maintained systems.</p></div>{gapcard()}</div></div></section>'
  if s['slug']=='ac-upgrades':
    b+=f'<section class="sec alt"><div class="wrap">{r22()}</div></section>'
  if s['slug']=='repairs-replacements':
    b+=f'<section class="sec loopsec"><div class="wrap">{sec_h("The refrigerant loop","How a repair call goes","",c=True)}{loop()}</div></section>'
  if s['mode'] in ('cool','heat') and s['slug']!='repairs-replacements':
    b+=f'<section class="sec alt"><div class="wrap">{sec_h("Equipment we install","Goodman · Trane · Rheem","We perform repairs on all major brands.")}{brands()}</div></section>'
  if s['slug'] in ('air-conditioning','repairs-replacements','hvac'):
    b+=f'<section class="sec"><div class="wrap"><div class="rev-g"><div>{sec_h("Service tags","A customer on a whole new system")}</div>{svc_tags(stars_only=[])}</div></div></section>'
  rel=[x for x in SERVICES if x is not s and (x['mode']==s['mode'] or x['slug'] in ('repairs-replacements','maintenance-program'))][:3]
  b+=f'<section class="sec"><div class="wrap"><div class="fq-g"><div>{sec_h("Questions","Good to know")}{faqs_html(s["faqs"])}</div><div>{sec_h("Next zones","Related services")}{zones(items=rel)}</div></div></div></section>'
  b+=cta_band(E(s['cta'][0]),E(s['cta'][1]))
  sch=[crumbs_schema(cr),faq_schema(s['faqs']),{"@context":"https://schema.org","@type":"Service","name":s['name'],"serviceType":s['name'],"description":s['lead'],"provider":{"@id":BIZ_ID,"@type":"HVACBusiness","name":NAME,"telephone":"+1-903-455-8416"},"areaServed":[{"@type":"AdministrativeArea","name":n} for n in ["Hunt County, TX","Rockwall County, TX","Collin County, TX"]],"url":BASE+f}]
  return page(f,f"{s['name']} in Greenville, TX | Greenville Air & Heat",f"{s['short']} Greenville Air & Heat serves Greenville, Hunt, Rockwall and Collin Counties. Call (903) 455-8416.",b,sch)
def areas():
  cards=''.join(f'<a class="ccard" href="{c["slug"]}.html" data-r><span class="lcd"><i class="dot"></i>{sum(1 for a in AREAS if a[3]==k)} TOWNS</span><h3>{c["name"]}</h3><p>{E(c["lead"])}</p><span class="zgo">Open {c["name"]} <b aria-hidden="true">▸</b></span></a>' for k,c in COUNTIES.items())
  beyond=', '.join(a[0] for a in AREAS if a[3]=='beyond')
  b=phero("Service Areas",[("index.html","Home"),("areas.html","Service Areas")],"We cover large areas of Hunt, Collin and Rockwall Counties, from our shop at 2905 TX-34 in Greenville.",["fleet2","van"],"DUCTWORK · 27 TOWNS","cool",kick="Ductwork map")
  b+=f'<section class="sec"><div class="wrap">{sec_h("Where the air goes","Every town on our list","Hover or tap a county to light up its towns.")}{areamap()}</div></section>'
  b+=f'<section class="sec alt"><div class="wrap">{sec_h("By county","Three counties, one crew")}<div class="ccards">{cards}</div><p class="beyond">Beyond the three counties, we also serve {beyond}.</p></div></section>'
  b+=cta_band("In one of these towns?","Call and we'll get a truck headed your way.")
  return page('areas.html',"Service Areas | Greenville Air & Heat | Hunt, Rockwall & Collin County TX","Greenville Air & Heat serves 27 North Texas towns including Greenville, Commerce, Royse City, Rockwall, Fate, Heath, McKinney, Princeton, Wylie and Sulphur Springs.",b,[crumbs_schema([("index.html","Home"),("areas.html","Service Areas")])])
def county(k):
  c=COUNTIES[k]; f=c['slug']+'.html'; cr=[("index.html","Home"),("areas.html","Service Areas"),(f,c['name'])]
  towns=sorted([a for a in AREAS if a[3]==k],key=lambda a:miles(a[1],a[2]))
  tl=''.join(f'<li data-r><b>{a[0]}</b><span>about {round(miles(a[1],a[2]))} mi from our shop</span></li>' for a in towns)
  b=phero(f"A/C, Heating &amp; Electrical in {c['name']}",cr,E(c['lead']),{"hunt":["fleet"],"rockwall":["truck"],"collin":["fleet2"]}[k],f"DUCT · {c['name'].upper()}",{"hunt":"care","rockwall":"cool","collin":"heat"}[k],kick=f"{len(towns)} towns · near {c['lake']}")
  ps=''.join(f'<p>{E(p)}</p>' for p in c['p'])
  b+=f'<section class="sec"><div class="wrap"><div class="sv-g"><div class="sv-b" data-r><span class="kick"><i></i>{c["name"]}</span><h2>Serving {c["name"]}, Texas</h2>{ps}</div><aside class="sv-a"><div class="card vslot"><h3>Towns we cover</h3><ul class="towns">{tl}</ul><p class="small">Distances are straight-line from 2905 TX-34.</p></div></aside></div></div></section>'
  b+=f'<section class="sec alt"><div class="wrap">{sec_h("On the map",c["name"]+" towns, lit up")}{areamap(focus=k)}</div></section>'
  b+=f'<section class="sec"><div class="wrap">{sec_h("Available in "+c["name"],"Every zone, every town")}{zones()}</div></section>'
  b+=cta_band(f"Calling from {c['name']}?","Rapid emergency service 7 days a week, or a time that's convenient for you.")
  sch=[crumbs_schema(cr),{"@context":"https://schema.org","@type":"Service","name":f"HVAC and electrical service in {c['name']}, TX","provider":{"@id":BIZ_ID,"@type":"HVACBusiness","name":NAME},"areaServed":[{"@type":"AdministrativeArea","name":c['name']+", TX"}]+[{"@type":"City","name":a[0]+", TX"} for a in towns]}]
  return page(f,f"HVAC & Electrical in {c['name']}, TX | Greenville Air & Heat",f"Air conditioning, heating and electrical service in {c['name']}, TX: {', '.join(a[0] for a in towns)}. Call Greenville Air & Heat at (903) 455-8416.",b,sch)
def about():
  b=phero("About Greenville Air &amp; Heat",[("index.html","Home"),("about.html","About")],"A family-owned business that has serviced the air conditioning industry for over 50 years, with over 30 years of experience in the electrical industry.",["truck","fleet"],"ABOUT · FAMILY OWNED","care",kick="Family owned")
  b+=f'''<section class="sec"><div class="wrap"><div class="sv-g"><div class="sv-b" data-r><span class="kick"><i></i>Our story</span><h2>Air conditioning, heating and electrical, all under one roof</h2>
<p>Greenville Air &amp; Heat specializes in air conditioning, heating and electrical work. Our company is a family-owned business that has serviced the air conditioning industry for over 50 years and has over 30 years of experience in the electrical industry.</p>
<p>We perform residential, commercial and industrial services in Hunt and Rockwall Counties, and our service area reaches into Collin County too. We have been serving the Hunt County area for many years, keeping homes cool in the summer and heating them in the winter. We take pride in the reputation we have worked so hard to earn in this area.</p>
<p>Our technicians are fully trained and have many years of experience in the industry. They are third and fourth generations of working in this industry.</p><p class="pull">Call Greenville Air &amp; Heat for fast, affordable, quality service you can count on.</p></div>
<aside class="sv-a" data-r><div class="card eddie"><span class="lcd"><i class="dot y"></i>MASTER ELECTRICIAN</span><h3>{EDDIE}</h3><p>Eddie Sanders is a Master Electrician with over 32 years of experience, with the know-how to upgrade your panel and make sure the work is done to code and done safely.</p>
<div class="plates"><div class="plate"><small>Texas A/C contractor</small><b>{TACL}</b></div><div class="plate"><small>Texas electrical contractor</small><b>{TECL}</b></div></div></div></aside></div></div></section>'''
  b+=f'<section class="sec alt"><div class="wrap"><div class="why-g"><div>{sec_h("System check","What you get with us")}{syscheck()}</div><div class="gwrap">{sec_h("Gauge readings","By the numbers")}{gauges()}</div></div></div></section>'
  ph=''.join(f'<figure class="pm" data-r><img src="assets/img/{n}.webp" alt="{E(PHOTO_ALT[n])}" loading="lazy" width="1600" height="900"><figcaption>{E(PHOTO_CAP[n])}</figcaption></figure>' for n in ["fleet2","van"])
  b+=f'<section class="sec"><div class="wrap">{sec_h("Photo mode","On the road")}<div class="pms">{ph}</div></div></section>'
  b+=f'<section class="sec alt"><div class="wrap">{sec_h("Equipment we install","Goodman · Trane · Rheem")}{brands()}{finance()}</div></section>'
  b+=cta_band("Meet the family behind the trucks","Call Greenville Air & Heat for fast, affordable, quality service you can count on.")
  return page('about.html',"About | Greenville Air & Heat, Family-Owned HVAC & Electrical in Greenville TX","Family-owned Greenville Air & Heat has served the air conditioning industry for over 50 years and the electrical industry for over 30. Licensed TACL B022990E and TECL 23975.",b,[crumbs_schema([("index.html","Home"),("about.html","About")])])
def specials():
  b=phero("Specials &amp; Financing",[("index.html","Home"),("specials.html","Specials")],"We offer specials throughout the year to our customers. This day and time every little bit of savings can help.",["van","fleet2"],"SAVINGS · NOW RUNNING","heat",kick="Coupons on the thermostat")
  b+=f'<section class="sec"><div class="wrap">{sec_h("Current specials","Mention these when you call")}{coupons()}</div></section>'
  b+=f'<section class="sec alt"><div class="wrap">{sec_h("Pay your way","Financing &amp; payment","Financing is available through our partners.")}{finance()}</div></section>'
  b+=f'<section class="sec"><div class="wrap"><div class="gp-g"><div>{sec_h("Members save more","Greenville Air Advantage Program","Members get reduced pricing on any parts, labor or Freon, a $250.00 credit towards an indoor or outdoor unit and a $500.00 credit towards an entire replacement system.")}<p><a class="btn ghost" href="maintenance-program.html">About the program</a></p></div>{gapcard()}</div></div></section>'
  b+=cta_band("Book your $69 fall tune-up","First time customers: mention the ad when you schedule. Valid until December 31, 2026.")
  off={"@context":"https://schema.org","@type":"Offer","name":"Fall Tune-Up special","price":"69.00","priceCurrency":"USD","validThrough":"2026-12-31","eligibleCustomerType":"New customers","offeredBy":{"@id":BIZ_ID}}
  return page('specials.html',"Specials & Financing | $69 Fall Tune-Up | Greenville Air & Heat","$69.00 fall tune-up for first-time customers (valid until December 31, 2026), 10% senior discount on service calls, and financing through GreenSky, Wells Fargo and OneMain Financial.",b,[crumbs_schema([("index.html","Home"),("specials.html","Specials")]),off])
def careers():
  jobs=''.join(f'<article class="job" data-r><span class="lcd"><i class="dot g"></i>NOW HIRING</span><h3>{j}</h3><p>{E(t)} Email us to apply with Greenville Air &amp; Heat and be a part of our winning team.</p><a class="btn ghost sm" href="mailto:{EMAIL}?subject={E(("Application: "+j).replace(" ","%20"))}">{I["mail"]} Apply by email</a></article>' for j,t in JOBS)
  b=phero("Careers",[("index.html","Home"),("careers.html","Careers")],"If you are interested in being a part of our winning team here at Greenville Air &amp; Heat, let us know.",["fleet"],"CREW · NOW HIRING","power",kick="Want to be a team member?")
  b+=f'<section class="sec"><div class="wrap">{sec_h("Open positions","Apply now for these positions")}<div class="jobs">{jobs}</div><p class="center small">Email {EMAIL} with your experience, or call {PHONE}.</p></div></section>'
  b+=cta_band("Ready to join the crew?","Call the shop and ask about open positions.")
  return page('careers.html',"Careers | HVAC & Electrician Jobs in Greenville TX | Greenville Air & Heat","Greenville Air & Heat is hiring: Journeyman Electrician, Apprentice Electrician, HVAC Service Technician, HVAC Installer and HVAC Installer Assistant in Greenville, TX.",b,[crumbs_schema([("index.html","Home"),("careers.html","Careers")])])
def contact():
  b=phero("Contact Us",[("index.html","Home"),("contact.html","Contact")],"Contact us for all your A/C and heating needs, plus electrical. Call, email or build a service request below.",["truck"],"CONTACT · TX-34","cool",kick="Save point")
  b+=f'<section class="sec" id="builder"><div class="wrap">{sec_h("Service call builder","Tell us what\'s going on","Pick your system and what you need. We\'ll put it into an email for you.")}{builder()}</div></section>'
  b+=f'''<section class="sec alt"><div class="wrap"><div class="cg"><a class="ccard" href="tel:{TEL}" data-r><span class="ic">{I['phone']}</span><h3>Call</h3><p class="big">{PHONE}</p><p>Rapid emergency service 7 days a week.</p></a>
<a class="ccard" href="mailto:{EMAIL}" data-r><span class="ic">{I['mail']}</span><h3>Email</h3><p class="big em2">{EMAIL}</p><p>For quotes, questions and applications.</p></a>
<a class="ccard" href="{DIRS}" rel="noopener" data-r><span class="ic">{I['pin']}</span><h3>Visit</h3><p class="big">{STREET}</p><p>{CITY}, {REGION} {ZIP}</p></a></div>{homebase()}</div></section>'''
  b+=cta_band("Prefer to talk it through?","Call and a real person on TX-34 picks up.")
  return page('contact.html',"Contact Greenville Air & Heat | (903) 455-8416 | 2905 TX-34, Greenville TX","Call (903) 455-8416, email greenvilleair@att.net or visit 2905 TX-34, Greenville, TX 75402. Hours Mon–Fri 7 AM–7 PM, Sat–Sun 9 AM–3 PM.",b,[crumbs_schema([("index.html","Home"),("contact.html","Contact")]),biz_schema()])
def notfound():
  pre=f'/{REPO}/'
  b=f'''<section class="nf"><canvas class="air" data-air aria-hidden="true"></canvas><div class="wrap"><span class="lcd mode"><i class="dot r"></i>ERROR · NO AIRFLOW</span><h1>This vent doesn't connect to anything.</h1><p class="lead">That page isn't in the ductwork. Let's get you back to a room with air.</p>
<div class="ctas"><a class="btn call" href="{pre}index.html">Back to home</a><a class="btn ghost" href="{pre}services.html">All services</a><a class="btn ghost" href="tel:{TEL}">{I['phone']} {PHONE}</a></div></div></section>'''
  return head('404.html',"Page not found | Greenville Air & Heat","That page isn't here.",abs_=True)+header('404.html',pre)+f'<main id="main">{b}</main>'+footer(pre)
