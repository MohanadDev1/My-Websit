"""Run from any directory using Python 3.9 or newer."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json,re
root=Path(__file__).resolve().parent
class Page(HTMLParser):
 def __init__(self,path):
  super().__init__()
  self.ids=set()
  self.refs=[]
  self.headings=0
  self.src=path.read_text(encoding='utf8')
  self.feed(self.src)
  assert self.headings==1,path
  assert json.loads(re.search(r'<script type="application/ld\+json">(.+?)</script>',self.src)[1])['name']=='Mohanad Hani'
 def handle_starttag(self,tag,pairs):
  a=dict(pairs)
  if 'id' in a:
   assert a['id'] not in self.ids
   self.ids.add(a['id'])
  if tag=='img':assert 'alt' in a
  if tag=='h1':self.headings+=1
  if tag=='html':assert (a['lang'],a['dir']) in [('ar','rtl'),('en','ltr')]
  if a.get('target')=='_blank':assert 'noopener' in a['rel']
  for attr in ['src','href']:
   if attr in a:
    assert a[attr] not in ('','#')
    self.refs.append(a[attr])
pages={p.name:Page(p) for p in root.glob('*.html')}
assert set(pages)=={'index.html','en.html','dalilak.html','dalilak-en.html','jadeed.html','jadeed-en.html'}
for name,p in pages.items():
 for link in p.refs:
  u=urlsplit(link)
  if u.scheme:
   assert u.scheme in ('https','mailto')
   continue
  assert (root/(u.path or name)).is_file(),link
  if u.fragment:assert u.fragment in pages[u.path or name].ids,link
for name in ['index.html','en.html']:
 assert 'jadeed' in pages[name].ids
 assert ('أقود فريق' if name=='index.html' else 'I lead the team') in pages[name].src
 assert ('قيد التطوير' if name=='index.html' else 'In development') in pages[name].src
 assert 'assets/cairo-' in pages[name].src
 for repo in ['Dalilak','EMT-Website','CoderaTube','My-Websit']:
  assert 'https://github.com/MohanadDev1/'+repo in pages[name].refs
for name,case in [('index.html','jadeed.html'),('en.html','jadeed-en.html')]:
 assert case in pages[name].refs and case+'#plan' in pages[name].refs
 assert name+'#jadeed' in pages[case].refs
 assert {'agile','plan','example','gps','manual'} <= pages[case].ids
 for item in ['Flutter','Dart','Agile']:
  assert item in pages[name].src and item in pages[case].src
 assert '23' in pages[case].src
for font in re.findall(r'url\((.*?)\)',(root/'style.css').read_text(encoding='utf8')):
 assert (root/font).is_file()
assert (root/'Mohanad-Hani-CV.pdf').read_bytes().startswith(b'%PDF-')
print('OK:',len(pages),'pages,',sum(len(p.refs) for p in pages.values()),'references checked (external URLs checked for format only).')
