"""Build the live site (site/) from the hand-written page in tools/template/.

Copies the template page and stylesheet, copies the images it uses, stamps every
local stylesheet and image link with a short content hash (so returning visitors
never get a stale cached file) and corrects each photo's width/height attributes.
Run: python3 tools/build_site.py
"""
import hashlib, os, re, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
TPL = os.path.join(HERE, 'template')
OUT = os.path.join(ROOT, 'site')
SOURCES = [os.path.join(ROOT, 'photos'), os.path.join(ROOT, 'logo')]

page = open(os.path.join(TPL, 'index.html'), encoding='utf-8').read()
css = open(os.path.join(TPL, 'style.css'), encoding='utf-8').read()

needed = sorted(set(re.findall(r'(?:src|href)="img/([^"?]+)"', page)))
found = {}
for name in needed:
    for d in SOURCES:
        f = os.path.join(d, name)
        if os.path.exists(f):
            found[name] = f
            break
missing = [n for n in needed if n not in found]
if missing:
    raise SystemExit('Missing images: ' + ', '.join(missing))

# start from a clean site/ so files the page no longer uses are not published
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, 'img'))
for name, f in found.items():
    shutil.copy(f, os.path.join(OUT, 'img', name))
open(os.path.join(OUT, 'style.css'), 'w', encoding='utf-8').write(css)

def dims(m):
    tag = m.group(0)
    src = re.search(r'src="(img/[^"?]+)"', tag)
    if not src or not src.group(1).endswith('.webp'):
        return tag
    w, h = Image.open(os.path.join(OUT, src.group(1))).size
    tag = re.sub(r'\swidth="\d+"', f' width="{w}"', tag)
    return re.sub(r'\sheight="\d+"', f' height="{h}"', tag)
page = re.sub(r'<img\s[^>]+>', dims, page)

def stamp(m):
    attr, path = m.group(1), m.group(2)
    digest = hashlib.sha1(open(os.path.join(OUT, path), 'rb').read()).hexdigest()[:8]
    return f'{attr}="{path}?v={digest}"'
page = re.sub(r'(src|href)="((?:img/[^"?]+)|style\.css)"', stamp, page)

open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
print(f'built site/ with {len(needed)} images')
