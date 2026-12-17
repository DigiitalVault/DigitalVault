"""Validate generated local HTML and product checkout destinations (no network)."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json,re,sys
ROOT=Path(__file__).resolve().parent
SITE=ROOT/'site'
errors=[]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.ids=[];self.references=[];self.h1=0;self.lang=False;self.title=False;self.desc=False;self.skip=False;self.img=0;self.buys=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html':self.lang=bool(a.get('lang'))
        if tag=='h1':self.h1+=1
        if tag=='title':self.title=True
        if tag=='meta' and a.get('name')=='description':self.desc=bool(a.get('content'))
        if a.get('id'):self.ids.append(a['id'])
        if tag=='a' and a.get('href')=='#main':self.skip=True
        if tag=='img':
            self.img+=1
            if not a.get('alt'):errors.append('Missing image alt text')
        if tag=='a' and (a.get('aria-label','').startswith('Buy ') or (a.get('href','').startswith('https://gumroad.com/checkout'))):self.buys.append(a['href'])
        if tag in ('a','link') and a.get('href'):self.references.append(a['href'])
        if tag in ('img','script') and a.get('src'):self.references.append(a['src'])
pmap={}
for p in sorted(SITE.glob('*.html')):
    page=Page();page.feed(p.read_text(encoding='utf-8'));pmap[p.name]=page
    if not page.lang or not page.title or not page.desc or not page.skip or page.h1!=1 or 'main' not in page.ids:errors.append(f'{p.name}: language, title, description, skip link, unique H1 or main landmark missing')
    if len(set(page.ids))!=len(page.ids):errors.append(f'{p.name}: duplicate element ID')
for name,page in pmap.items():
    for ref in page.references:
        u=urlsplit(ref)
        if u.scheme or u.netloc:continue
        target=(SITE/unquote(u.path)).resolve() if u.path else SITE/name
        if not target.exists():errors.append(f'{name}: broken local link {ref}');continue
        if u.fragment and target.name in pmap and unquote(u.fragment) not in pmap[target.name].ids:errors.append(f'{name}: missing target {ref}')
config=json.loads((ROOT/'config.json').read_text(encoding='utf-8'))
for product in config['products']:
    p=SITE/('product-'+product['id']+'.html')
    s=p.read_text(encoding='utf-8')
    if product['status']=='available':
        dest=product.get('checkout') or product['url']
        if dest.replace('&','&amp;') not in s:errors.append(f'{p.name}: missing purchase link')
    else:
        if 'Coming soon' not in s or 'Buy on Gumroad' in s:errors.append(f'{p.name}: incorrect unavailable state')
if not config.get('domain') and (SITE/'sitemap.xml').exists():errors.append('Unconfigured domain should not create a fake sitemap')
if not config.get('adsense_publisher_id') and (SITE/'ads.txt').exists():errors.append('Unconfigured publisher should not create ads.txt')
for p in SITE.rglob('*'):
    if p.is_file() and p.suffix.lower() in ('.pdf','.csv','.zip','.env','.txt') and p.name not in ('robots.txt','ads.txt'):
        errors.append('Private or unexpected file within public site: '+str(p))
if errors:
    print('\n'.join(errors));sys.exit(1)
print('PASS:',len(pmap),'HTML pages checked; all local links and anchors exist; every page has a unique H1, title, description, language, and skip link; product links and upcoming states match configuration.')
