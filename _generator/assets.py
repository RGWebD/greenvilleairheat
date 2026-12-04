import re, cairosvg
from PIL import Image, ImageFilter, ImageDraw, ImageFont
W='/workspace/greenville-work/'
M={'truck':('old/img/12938.jpg',2),'fleet':('old/img/13046.jpg',2),'fleet2':('old/img/13066.jpg',2.5),'van':('old/img/13180.jpg',3),
   'u-goodman':('old/img/13021.jpg',1.6),'u-trane':('old/img/6993.png',1.6),'u-rheem':('old/img/11933.png',1.3)}
for k,(s,sc) in M.items():
  im=Image.open(W+s)
  im=im.convert('RGBA') if im.mode in('RGBA','P') else im.convert('RGB')
  im=im.resize((round(im.width*sc),round(im.height*sc)),Image.LANCZOS)
  if im.mode=='RGB': im=im.filter(ImageFilter.UnsharpMask(radius=2,percent=70,threshold=2))
  im.save(f'site/assets/img/{k}.webp',quality=82,method=6); print(k,im.size)
# GAH traced paths
s=open(W+'gah_raw.svg').read()
P=''.join(re.sub(r' fill="[^"]*"','',p) for p in re.findall(r'<path[^>]*/>',s))
open('gah_paths.txt','w').write(P)
def emblem(ring=True,bg=None):
  # 640x520 canvas; disc centre (250,270) r 225; GAH scaled .5 (1296x912 -> 648x456) placed at (-20,40)
  rt=''
  if ring:
    rt='''<defs><path id="rtop" d="M70 270 A180 180 0 0 1 430 270"/><path id="rbot" d="M86 300 A166 166 0 0 0 414 300"/><path id="rrt" d="M405 160 A188 188 0 0 1 405 380"/></defs>
<text font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="31" letter-spacing="1.5" fill="#4cc3f0"><textPath href="#rtop" startOffset="3%">AIR CONDITIONING</textPath></text>
<text font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="28" letter-spacing="2" fill="#ff3b3b"><textPath href="#rrt" startOffset="50%" text-anchor="middle">HEATING</textPath></text>
<text font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="31" letter-spacing="3" fill="#ffd23f"><textPath href="#rbot" startOffset="57%" text-anchor="middle">ELECTRICAL</textPath></text>'''
  b=f'<rect width="640" height="520" fill="{bg}"/>' if bg else ''
  return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 36 520 470">{b}<defs><radialGradient id="gl" cx="45%" cy="45%" r="60%"><stop offset="0" stop-color="#bff7ff"/><stop offset=".35" stop-color="#3fb3b8"/><stop offset=".75" stop-color="#0b3c3a"/><stop offset="1" stop-color="#03110f"/></radialGradient></defs>
<circle cx="250" cy="270" r="228" fill="#050a08"/><circle cx="250" cy="270" r="222" fill="none" stroke="#0d6b3c" stroke-width="6"/><circle cx="250" cy="270" r="146" fill="url(#gl)"/>{rt}
<g transform="translate(52,116) scale(.37)" fill="#0f8a49" stroke="#fff" stroke-width="16" paint-order="stroke" stroke-linejoin="round">{P}</g></svg>'''
open('site/assets/emblem.svg','w').write(emblem())
# simple mark (no ring) for header: GAH only
open('site/assets/gah.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1296 912"><g fill="currentColor">{P}</g></svg>')
fav=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><radialGradient id="g" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#9df0ff"/><stop offset=".45" stop-color="#2a9da3"/><stop offset="1" stop-color="#04201b"/></radialGradient></defs><circle cx="256" cy="256" r="248" fill="#050a08"/><circle cx="256" cy="256" r="236" fill="url(#g)" stroke="#0d6b3c" stroke-width="16"/>
<g transform="translate(20,70) scale(.36)" fill="#11a556" stroke="#fff" stroke-width="34" paint-order="stroke" stroke-linejoin="round">{P}</g></svg>'''
open('site/assets/favicon.svg','w').write(fav)
for sz,n in [(16,'favicon-16.png'),(32,'favicon-32.png'),(180,'apple-touch-icon.png'),(512,'icon-512.png')]:
  cairosvg.svg2png(bytestring=fav.encode(),write_to='site/assets/'+n,output_width=sz,output_height=sz)
Image.open('site/assets/icon-512.png').save('site/assets/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
cairosvg.svg2png(bytestring=emblem(bg='#e9efe9').encode(),write_to='/workspace/greenville-work/emblem_prev.png',output_width=520)
cairosvg.svg2png(bytestring=emblem().encode(),write_to='site/assets/emblem.png',output_width=520)
# OG image
og=Image.new('RGB',(1200,630),(5,39,26)); t=Image.open('site/assets/img/fleet.webp').convert('RGB')
t=t.resize((1200,round(t.height*1200/t.width))); og.paste(t,(0,0))
d=ImageDraw.Draw(og,'RGBA'); d.rectangle((0,420,1200,630),fill=(5,39,26,235))
em=Image.open('site/assets/emblem.png').convert('RGBA'); em.thumbnail((230,190)); og.paste(em,(36,428),em)
f1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',52); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28)
d.text((290,460),"Greenville Air & Heat",font=f1,fill='white'); d.text((292,535),"A/C · Heating · Electrical  ·  Greenville, TX  ·  (903) 455-8416",font=f2,fill=(190,235,210))
og.save('site/assets/og.jpg',quality=85); print('ok')
