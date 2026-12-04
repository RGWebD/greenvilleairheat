import os, re, shutil, glob, sys
from b3 import *
OUT='site'
os.makedirs(OUT+'/assets',exist_ok=True)
pages={'index.html':home(),'services.html':services(),'areas.html':areas(),'about.html':about(),'specials.html':specials(),'careers.html':careers(),'contact.html':contact(),'404.html':notfound()}
for s in SERVICES: pages[s['slug']+'.html']=svc_page(s)
for k,c in COUNTIES.items(): pages[c['slug']+'.html']=county(k)
for f,h in pages.items(): open(f'{OUT}/{f}','w').write(h)
open(OUT+'/assets/styles.css','w').write(''.join(open(f'src/{x}.css').read() for x in 'abcd')); shutil.copy('src/script.js',OUT+'/assets/script.js')
urls=[p for p in ALLPAGES]
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc></url>' for u in urls)+'</urlset>')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
llms=f"""# {NAME}
> Family-owned air conditioning, heating and electrical contractor in Greenville, Texas. {TAG}

- Phone: {PHONE}
- Email: {EMAIL}
- Address: {STREET}, {CITY}, {REGION} {ZIP}
- Hours: Mon–Fri 7 AM–7 PM; Sat–Sun 9 AM–3 PM. Rapid emergency service 7 days a week.
- Licenses: Texas A/C contractor {TACL}; Texas electrical contractor {TECL}. Master Electrician: Eddie Sanders (over 32 years of experience).
- Experience: over 50 years in the air conditioning industry; over 30 years in the electrical industry. Technicians are third and fourth generation in the trade.
- Customers: residential, commercial and industrial.
- Service area: Hunt, Rockwall and Collin Counties: {', '.join(a[0] for a in AREAS)}.
- Brands installed: Goodman, Trane, Rheem. Repairs on all major brands.
- Specials: $69.00 Fall Tune-Up for first-time customers, valid until December 31, 2026; 10% senior citizen discount on service calls.
- Financing: {', '.join(FINANCE)}. Payment: {', '.join(PAY)}.
- Maintenance: Greenville Air Advantage Program (GAP): spring and fall precision tune-up, priority scheduling, reduced pricing on parts, labor and Freon, $250 credit toward an indoor or outdoor unit, $500 credit toward an entire replacement system.

## Pages
""" + '\n'.join(f"- [{s['name']}]({BASE}{s['slug']}.html): {s['short']}" for s in SERVICES) + '\n' + '\n'.join(f"- [{n}]({BASE}{f})" for f,n in [("services.html","Services"),("areas.html","Service areas"),("hunt-county.html","Hunt County"),("rockwall-county.html","Rockwall County"),("collin-county.html","Collin County"),("about.html","About"),("specials.html","Specials & financing"),("careers.html","Careers"),("contact.html","Contact")])+'\n'
open(OUT+'/llms.txt','w').write(llms)
# checks
bad=[]
for f in glob.glob(OUT+'/*.html'):
  t=open(f).read(); vis=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
  for pat in [r'per their',r'from their site',r'their website',r'according to',r'please confirm',r'call to confirm',r'unconfirmed',r'as listed',r'greenvilleairandheat\.com',r'\{[A-Z_]+\}',r'\binsured\b',r'\bEPA\b',r'R-410A']:
    if re.search(pat,vis,re.I): bad.append((f,pat))
  ids=re.findall(r'\sid="([^"]+)"',t); d=[i for i in set(ids) if ids.count(i)>1]
  if d: bad.append((f,'dup ids '+str(d)))
  for h in re.findall(r'(?:href|src)="([^"#?]+)',t):
    if h.startswith(('http','mailto','tel','sms','data','/')): continue
    if not os.path.exists(os.path.join(OUT,h)): bad.append((f,'missing '+h))
allt=' '.join(open(f).read() for f in glob.glob(OUT+'/*.html'))
for kw in ['Heat pumps','Gas furnaces','2-stage','90 percent','Propane','Thermostats','Air cleaners','Panel upgrades','GreenSky','OneMain','Wells Fargo','$69.00','10%','Journeyman','Apprentice','HVAC Installer Assistant','Sulphur Springs','Union Valley','Poetry']:
  if kw.lower() not in allt.lower(): bad.append(('ALL','missing content '+kw))
print('pages',len(pages)); print('\n'.join(map(str,bad)) or 'checks ok')
