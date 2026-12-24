"""Layout C ("Showcase"): image-led, card-based layout in the spirit of photo-heavy interior sites.
Full-screen hero, feature cards with icons, tall image tiles with text overlays, services grid, form.
Run: python3 tools/build_showcase.py   (writes ../variants/white-blue)"""
import os, shutil, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import SITE, PLACEHOLDER as P

OUT = os.path.join(HERE, '..', 'variants', 'white-blue')  # previous white + logo-blue design, kept as an option
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
IMGS = ['reception', 'workspace', 'villa', 'materials', 'boardroom', 'kitchen']
SCENE = {'#1A1D22': '#F3F7FD', '#CDD2DA': '#0050B5', '#5E636D': '#8FA9D6', '#3F6FD8': '#007FE8', '#22262D': '#E8EFFA',
         '#2A2F37': '#DCE6F5', '#1E2228': '#EDF2FB', '#263247': '#D6E3F7', '#2A2E35': '#E2EAF7', '#2A3A55': '#C9DAF3',
         '#3A3F48': '#B9CBE9', '#34465F': '#C2D4F0', '#E9D9B4': '#F7E7BF'}
for f in [f'sample-{n}.svg' for n in IMGS]:
    src = os.path.join(HERE, '..', 'dist', 'img', f)
    if f.endswith('.svg'):  # light version of the illustration for the white site
        t = open(src).read()
        for i, k in enumerate(SCENE): t = t.replace(k, f'@@{i}@@').replace(k.lower(), f'@@{i}@@')
        for i, v in enumerate(SCENE.values()): t = t.replace(f'@@{i}@@', v)
        open(os.path.join(OUT, 'img', f), 'w').write(t)
    else:
        shutil.copy(src, os.path.join(OUT, 'img', f))
LOGO2 = os.path.join(HERE, '..', 'logo')  # client's new peacock-E logo (Dec 2026), white keyed out
for f in ['logo-white-360.webp', 'logo-white-720.webp', 'logo-colour-360.webp', 'logo-colour-720.webp', 'icon-32.png', 'icon-180.png']:
    shutil.copy(os.path.join(LOGO2, f), os.path.join(OUT, 'img', f))
PHOTOS = os.path.join(HERE, '..', 'photos')  # real project photos from the company portfolio PDF
for f in os.listdir(PHOTOS):
    shutil.copy(os.path.join(PHOTOS, f), os.path.join(OUT, 'img', f))
def pic(name):  # real photo if we have one, else the sample illustration
    return f'img/{name}.webp' if os.path.exists(os.path.join(PHOTOS, name + '.webp')) else f'img/sample-{name}.svg'
esc = lambda s: html.escape(s, quote=True)

# Simple line icons (24x24, stroke = currentColor)
ICON = {
    'medal': '<circle cx="12" cy="9" r="5"/><path d="M9 13.5 7.5 21 12 18.5 16.5 21 15 13.5"/>',
    'workshop': '<path d="M3 20h18M5 20V9l7-5 7 5v11"/><path d="M9 20v-6h6v6"/>',
    'shield': '<path d="M12 3 4.5 6v6c0 4.5 3.2 7.8 7.5 9 4.3-1.2 7.5-4.5 7.5-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    'doc': '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 11h7M9 15h7M9 19h4"/>',
    'person': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    'layers': '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'tool': '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5a4 4 0 0 0-2-2z"/>',
}
def icon(k, size=44):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'

WHY = [
    ('medal', 'Working since 2021', 'Corporate fit-out, civil and modular work for leading companies, led by a founder with 15 years in commercial fit-out.'),
    ('chat', 'One coordinated conversation', 'We plan the work and manage trusted specialist teams for civil, modular, ceilings and finishes, so you deal with one partner, not five contractors.'),
    ('layers', 'Practical material advice', 'Laminates, flooring, ceilings, glass and lighting chosen for daily use, upkeep and budget, not only for the render.'),
    ('doc', 'Execution-minded planning', 'Measurements, drawings and specifications prepared so the site team can build exactly what was approved.'),
    ('tool', 'Work in occupied offices', 'Phased and after-hours execution so your teams keep working while we build.'),
    ('shield', 'Clean, documented handover', 'Snag review, final check of every service and a tidy handover, with support after you move in.'),
]
TILES = [
    ('ai-corporate-offices', 'Corporate offices', 'Workstations, cabins, collaboration areas', '#corporate'),
    ('ai-training-meeting', 'Training and meeting', 'Boardrooms, training rooms, conference spaces', '#projects'),
    ('kitchen-tall', 'Premium villas', 'Homes of 3,000 sq ft and above', '#villas'),
]
CORP = [
    ('ai-commercial-fitout', 'Commercial fit-out', 'Complete office interiors: partitions, workstations, cabins and finishes.'),
    ('npci', 'Civil and restoration', 'Masonry, waterproofing, toilet renovation and repair of existing spaces.'),
    ('ai-modular-joinery', 'Modular and joinery', 'Reception desks, storage, pantry units and custom furniture.'),
    ('ai-ceilings-acoustics', 'Ceilings and acoustics', 'Gypsum, grid and baffle ceilings, wall cladding and acoustic panels.'),
    ('lounge', 'Technical coordination', 'Electrical, lighting, plumbing, HVAC and life-safety works coordinated with the interior.'),
    ('ai-project-execution', 'Project execution', 'Site supervision, scheduling, quality checks and handover.'),
]
PROJECTS = [  # from the company portfolio; only NPCI and TVS are shown (client decision, 24 Dec 2026)
    ('npci', 'NPCI', 'Civil and interior works', '18,000'),
    ('tvs', 'TVS Sundram Fasteners', 'Toilet renovation and interior fit-out', '11,000'),
]
HOME = [('tv-unit', 'Living rooms and TV units'), ('kitchen', 'Modular kitchens'), ('wardrobe', 'Wardrobes and storage'),
        ('ai-villa-bedroom', 'Bedrooms'), ('kitchen-tall', 'Kitchen and utility storage'), ('ai-villa-lighting', 'Lighting and finishes')]
STEPS = [('Discover and measure', 'Site visit, brief and detailed measurements.'),
         ('Plan and specify', 'Layouts, materials, drawings and an itemised BOQ.'),
         ('Construct and coordinate', 'Civil, modular, ceiling and services work on one schedule.'),
         ('Review and hand over', 'Snag check, cleaning and a documented handover.')]

SVC_OPTION = {'Commercial fit-out': 'Corporate office fit-out', 'Civil and restoration': 'Civil or renovation work',
              'Modular and joinery': 'Modular and joinery', 'Ceilings and acoustics': 'Ceilings and finishes',
              'Technical coordination': 'Corporate office fit-out', 'Project execution': 'Corporate office fit-out'}

def concept(img):
    return '<i class="concept">Design concept</i>' if img.startswith('ai-') else ''

def svc_cards(items):
    return ''.join(f'<a class="svc" href="#contact" data-opt="{SVC_OPTION.get(t, "Corporate office fit-out")}" data-about="{esc(t)}"><img src="{pic(img)}" alt="{esc(t)}" width="1200" height="800" loading="lazy">{concept(img)}<span>{t}</span><small>{d}</small><em class="go">Enquire about this &rarr;</em></a>' for img, t, d in items)

def project_cards():
    out = []
    for img, client, scope, area in PROJECTS:
        media = f'<img src="{pic(img)}" alt="{esc(client)}: {esc(scope.lower())}" width="1019" height="624" loading="lazy">' if img else f'<div class="ph"><b>{esc(client)}</b></div>'
        out.append(f'<article class="proj">{media}<div><h3>{esc(client)}</h3><p>{esc(scope)}</p><span>{area} sq ft</span></div></article>')
    return ''.join(out)

GALLERY = [  # recent corporate work photos from the client, Dec 2026 (no client names)
    ('meeting-glass', 'Glass meeting room with hexagon privacy film', 'center 60%'),
    ('round-boardroom', 'Round boardroom table with wood veneer finish', 'center'),
    ('lounge', 'Breakout lounge with a feature ceiling', 'center'),
    ('marble-counter', 'Fluted marble counter, during installation', 'center'),
]

def gallery():
    return ''.join(f'<figure><img src="{pic(img)}" alt="{esc(cap)}" width="1200" height="800" loading="lazy" style="object-position:{pos}"><figcaption>{esc(cap)}</figcaption></figure>' for img, cap, pos in GALLERY)

def cards(items):
    return ''.join(f'<a class="svc" href="#contact" data-opt="Villa" data-about="{esc(t)}"><img src="{pic(img)}" alt="{esc(t)}" width="1200" height="800" loading="lazy">{concept(img)}<span>{t}</span><em class="go">Enquire about this &rarr;</em></a>' for img, t in items)

css = r'''
:root{color-scheme:light;--dark:#0A3A8F;--bg:#FFFFFF;--soft:#F4F7FC;
--ink:#0A3A8F;--muted:#3E5F9C;--line:#DCE6F5;--acc:#0050B5;--acc2:#003F99;--acc3:#007FE8;
--sans:"Jost",system-ui,"Segoe UI",sans-serif;--serif:"Cormorant Garamond",Georgia,serif}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 var(--sans);overflow-x:clip}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--sans);font-weight:600;line-height:1.1;margin:0}
p{margin:0 0 1em}
.wrap{max-width:1200px;margin:0 auto;padding:0 clamp(16px,4vw,32px)}
section{padding:clamp(64px,9vw,110px) 0}
.title{text-align:center;max-width:720px;margin:0 auto clamp(36px,5vw,56px)}
.title em{display:block;font:italic 600 24px/1.2 var(--serif);color:var(--acc);margin-bottom:6px}
.title h2{font-size:clamp(32px,4.4vw,48px)}
.title h2::after{content:"";display:block;width:64px;height:2px;background:var(--acc);margin:20px auto 0}
.title p{color:var(--muted);margin:18px auto 0;max-width:60ch}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 28px;border-radius:3px;background:var(--acc);color:#fff;text-decoration:none;font:500 16px var(--sans);border:0;cursor:pointer}
.btn:hover{background:var(--acc2)}
.btn.light{background:#fff;color:var(--acc);box-shadow:inset 0 0 0 1.5px var(--acc)}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
/* header over hero */
header{position:fixed;top:0;left:0;right:0;z-index:10;background:#fff;border-bottom:1px solid var(--line);transition:box-shadow .25s}
header.solid{box-shadow:0 2px 14px rgba(10,58,143,.1)}
header .wrap{display:flex;align-items:center;gap:20px;min-height:76px;color:var(--ink)}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none}
.brand img{height:46px;width:auto}
.brand{transition:opacity .25s}
header nav{margin-left:auto;display:flex;gap:26px}
header nav a{color:var(--ink);text-decoration:none;font-size:15px;font-weight:500;padding:10px 0}
header nav a:hover,header nav a.on{color:var(--acc);box-shadow:inset 0 -2px var(--acc3)}
.menu{display:none;margin-left:auto;background:none;border:1px solid var(--line);color:var(--ink);border-radius:4px;min-height:44px;padding:0 14px;font:inherit}
/* hero */
.hero{padding:120px 0 clamp(48px,6vw,80px);background:linear-gradient(180deg,#fff 0%,var(--soft) 100%)}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(28px,5vw,64px);align-items:center}
.hero .wordmark{width:min(520px,100%);height:auto}
.hero .tag{font:italic 600 clamp(26px,3.2vw,36px)/1.2 var(--serif);color:var(--acc);margin:22px 0 6px}
.hero .tag::after{content:"";display:block;width:64px;height:2px;background:var(--acc3);margin:16px 0 22px}
.hero h1.hl{font-size:clamp(22px,2.4vw,30px);line-height:1.25;color:var(--ink);margin:0 0 12px;max-width:26ch}
.hero p.sub{color:var(--muted);max-width:46ch;margin:0 0 28px;font-size:18px}
.hero figure{margin:0;position:relative;border-radius:10px;overflow:hidden;box-shadow:0 24px 60px rgba(10,58,143,.16);aspect-ratio:4/3}
.hero figure img{width:100%;height:100%;object-fit:cover}
.hero figcaption{position:absolute;left:12px;bottom:10px;font-size:12px;color:var(--ink);background:rgba(255,255,255,.9);padding:3px 10px;border-radius:3px}
/* why */
.why{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.why div{text-align:center;padding:36px 28px;border:1px solid var(--line);border-radius:6px;transition:transform .2s,box-shadow .2s}
.why div:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(20,24,32,.08)}
.why svg{color:var(--acc);margin:0 auto 16px}
.why h3{font-size:21px;margin-bottom:8px}
.why p{color:var(--muted);font-size:15px;margin:0}
/* tiles */
.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.tile{position:relative;display:block;border-radius:6px;overflow:hidden;color:var(--ink);text-decoration:none;aspect-ratio:3/4;box-shadow:0 8px 24px rgba(10,58,143,.08)}
.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
.tile:hover img{transform:scale(1.05)}

.tile div{position:absolute;left:14px;right:14px;bottom:14px;padding:20px 18px;z-index:1;text-align:center;background:rgba(255,255,255,.95);border-radius:5px}
.tile h3{font-size:24px}
.tile h3::after{content:"";display:block;width:48px;height:2px;background:var(--acc);margin:12px auto}
.tile p{margin:0;color:var(--muted);font-size:15px}
/* who */
.who{background:var(--soft);color:var(--ink);text-align:center;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}

.who p.body{max-width:70ch;margin:0 auto 28px;color:var(--muted)}
/* services */
.svcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.svc{display:block;text-decoration:none;border-radius:6px;overflow:hidden;background:var(--bg);box-shadow:0 1px 0 var(--line),0 8px 24px rgba(20,24,32,.06)}
.svc img{aspect-ratio:3/2;object-fit:cover;width:100%;transition:transform .5s}
.svc:hover img{transform:scale(1.04)}
.svc{position:relative}
.concept{position:absolute;top:10px;left:10px;z-index:2;background:rgba(255,255,255,.92);color:var(--ink);font:normal 500 12px var(--sans);padding:3px 9px;border-radius:3px}
.svc span{display:block;padding:16px 20px 4px;font-weight:500;font-size:18px;border-top:3px solid var(--acc)}
.svc small{display:block;padding:0 20px 18px;color:var(--muted);font-size:14.5px;line-height:1.5}
.svcs.plain .svc{position:relative}
.concept{position:absolute;top:10px;left:10px;z-index:2;background:rgba(255,255,255,.92);color:var(--ink);font:normal 500 12px var(--sans);padding:3px 9px;border-radius:3px}
.svc span{padding-bottom:4px}
.svc .go{display:block;padding:0 20px 16px;font:normal 500 14px var(--sans);color:var(--acc)}
.svc:hover .go{text-decoration:underline}
.sub-h{text-align:center;font-size:clamp(24px,3vw,30px);margin:clamp(48px,6vw,72px) 0 24px}
.gal{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.gal figure{margin:0;border-radius:6px;overflow:hidden;background:#fff;box-shadow:0 1px 0 var(--line),0 8px 24px rgba(10,58,143,.06)}
.gal img{width:100%;aspect-ratio:16/10;object-fit:cover;transition:transform .5s}
.gal figure:hover img{transform:scale(1.04)}
.gal figcaption{padding:14px 18px;color:var(--ink);font-size:15px;border-top:3px solid var(--acc)}
/* projects */
.projs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;max-width:900px;margin:0 auto}
.proj{border-radius:6px;overflow:hidden;background:var(--bg);box-shadow:0 1px 0 var(--line),0 8px 24px rgba(20,24,32,.06);display:flex;flex-direction:column}
.proj img,.proj .ph{aspect-ratio:1019/624;object-fit:cover;width:100%}
.proj .ph{display:grid;place-items:center;background:var(--soft);color:var(--acc)}
.proj .ph b{font:600 44px/1 var(--serif);letter-spacing:.08em}
.proj div:not(.ph){padding:18px 20px 20px;border-top:3px solid var(--acc);flex:1}
.proj h3{font-size:20px;margin-bottom:4px}
.proj p{margin:0 0 10px;color:var(--muted);font-size:15px}
.proj span{font:italic 600 20px var(--serif);color:var(--acc)}
.total{display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:6px 14px;margin-top:40px;text-align:center}
.total b{font:600 clamp(40px,5vw,56px)/1 var(--serif);color:var(--acc)}
.total span{color:var(--muted)}
.vals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;max-width:980px;margin:36px auto 34px;text-align:left}
.vals div{border-top:2px solid var(--acc);padding-top:14px}
.vals h3{color:var(--ink);font-size:18px;margin-bottom:6px}
.vals p{color:var(--muted);font-size:15px;margin:0}
.soft{background:var(--soft)}
.note{font-size:13px;color:var(--muted);text-align:center;margin-top:18px}
/* steps */
.steps{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;text-align:center}
.steps li{position:relative}
.steps li::before{content:"";position:absolute;top:32px;left:50%;right:-50%;height:2px;background:var(--line);z-index:0}
.steps li:last-child::before{display:none}
.steps i{position:relative;z-index:1;display:grid;place-items:center;width:64px;height:64px;margin:0 auto 14px;border-radius:50%;background:var(--bg);border:2px solid var(--acc);color:var(--acc);font:600 22px var(--serif);font-style:normal}
.steps b{display:block;font-weight:500;font-size:18px;margin-bottom:4px}
.steps span{display:block;font-size:14.5px;color:var(--muted);max-width:24ch;margin:0 auto}
/* cta */
.cta{position:relative;color:var(--ink);text-align:center;overflow:hidden}
.cta>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.cta::before{content:"";position:absolute;inset:0;background:rgba(255,255,255,.88);z-index:-1}
.cta h2{font-size:clamp(30px,4vw,46px);margin-bottom:12px}
.cta p{color:var(--muted)}
/* form */
.formwrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border-radius:8px;overflow:hidden;box-shadow:0 20px 50px rgba(20,24,32,.12);background:var(--bg)}
.formwrap>img{width:100%;height:100%;object-fit:cover}
.formwrap form{padding:clamp(24px,4vw,48px);display:grid;grid-template-columns:1fr 1fr;gap:14px}
.formwrap h3{grid-column:1/-1;font-size:28px;margin-bottom:4px}
input,select,textarea{font:inherit;font-size:16px;padding:12px 14px;min-height:48px;border:1px solid var(--line);border-radius:3px;background:var(--soft);color:var(--ink);width:100%}
label{display:grid;gap:4px;font-size:14px;font-weight:500}
textarea{min-height:100px;resize:vertical}
.full{grid-column:1/-1}
.chk{display:flex;gap:10px;align-items:center;font-weight:400}
.chk input{width:22px;min-height:22px;height:22px}
.ok{display:none;grid-column:1/-1;padding:12px 14px;background:var(--soft);border-left:3px solid var(--acc)}
/* contact */
.contact{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;text-align:center}
.contact div{padding:32px 24px;border:1px solid var(--line);border-radius:6px}
.contact svg{color:var(--acc);margin:0 auto 12px}
.contact h3{font-size:19px;margin-bottom:6px}
.contact p{margin:0;color:var(--muted)}
footer{background:var(--soft);color:var(--muted);font-size:14px;padding:44px 0 28px;border-top:1px solid var(--line)}
footer .cols{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:28px}
footer a{color:var(--acc);text-decoration:none}
footer h4{color:var(--ink);font:600 16px var(--sans);margin:0 0 10px}
footer ul{list-style:none;padding:0;margin:0;display:grid;gap:6px}
footer .base{border-top:1px solid var(--line);margin-top:32px;padding-top:18px;display:flex;flex-wrap:wrap;gap:8px 24px;font-size:13px}
.wa svg{margin-right:8px}
.wa{position:fixed;right:18px;bottom:18px;z-index:9;background:#1F9D55;color:#fff;text-decoration:none;border-radius:28px;min-height:52px;padding:0 20px;display:flex;align-items:center;font-weight:500;box-shadow:0 6px 20px rgba(0,0,0,.25)}
@media(max-width:900px){
 header nav{display:none;position:absolute;top:76px;left:0;right:0;background:#fff;box-shadow:0 10px 20px rgba(10,58,143,.1);flex-direction:column;gap:0;padding:6px 20px 16px}
 header nav.open{display:flex}header nav a{border-bottom:1px solid var(--line);padding:14px 0}
 .menu{display:block}
 .why,.svcs,.projs{grid-template-columns:1fr 1fr}
 .vals,.gal{grid-template-columns:1fr}
 .tiles,.contact{grid-template-columns:1fr}
 .hero .wrap{grid-template-columns:1fr;text-align:center}.hero .wordmark{margin:0 auto}.hero .tag::after{margin:16px auto 22px}.hero p.sub,.hero h1.hl{margin-left:auto;margin-right:auto}
 .tile{aspect-ratio:16/10}
 .steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:28px}
 .steps li:nth-child(2)::before{display:none}
 .formwrap{grid-template-columns:1fr}.formwrap>img{aspect-ratio:16/9;height:auto}
 footer .cols{grid-template-columns:1fr}
}
@media(max-width:560px){
 .wa{width:52px;height:52px;padding:0;justify-content:center;font-size:0;border-radius:50%}.wa svg{width:26px;height:26px;margin:0}
 footer{padding-bottom:90px}
 .why,.svcs,.projs{grid-template-columns:1fr}
 .formwrap form{grid-template-columns:1fr}
 .steps{grid-template-columns:1fr}.steps li::before{display:none}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
@media(prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
'''

hot = open(os.path.join(HERE, 'build.py')).read().split("hot = '''", 1)[1].split("'''", 1)[0].replace('\\\\', '\\')

page = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(SITE['name'])} | Commercial fit-out and premium villa interiors across India</title>
<meta name="description" content="Turnkey corporate office interiors and premium villa interiors across India, delivered from Chennai.">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(SITE['name'])} | Commercial fit-out and premium villa interiors">
<meta property="og:description" content="Commercial fit-out, civil and modular works for corporate offices across India, and premium villa interiors. Based in Chennai.">
<meta property="og:image" content="https://{SITE['domain']}/img/round-boardroom.webp">
<link rel="icon" href="img/icon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/icon-180.png">
<meta name="theme-color" content="#FFFFFF">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,600&family=Jost:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header id="hdr"><div class="wrap">
<a class="brand" href="#top" aria-label="{esc(SITE['name'])}, back to top"><img src="img/logo-colour-360.webp" width="360" height="90" alt=""></a>
<button class="menu" id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav"><a href="#about">About us</a><a href="#corporate">Services</a><a href="#projects">Projects</a><a href="#villas">Villas</a><a href="#process">Process</a><a href="#contact">Contact us</a></nav>
</div></header>

<main id="top">
<section class="hero"><div class="wrap">
<div>
<img class="wordmark" src="img/logo-colour-720.webp" width="720" height="180" alt="Elite Interior &amp; Groups">
<div class="tag">{SITE['tagline']}</div>
<h1 class="hl">Commercial fit-out and premium villa interiors across India</h1>
<p class="sub">Civil, modular, ceiling and finishing works for corporate offices, from first measurement to handover.</p>
<a class="btn" href="#contact">Book a free site visit</a>
</div>
<figure><img src="img/round-boardroom.webp" alt="Round boardroom table with wood veneer finish" width="1280" height="590" fetchpriority="high"><figcaption>Boardroom interior by Elite</figcaption></figure>
</div></section>

<section><div class="wrap">
<div class="title"><em>One partner, many trades</em><h2>Why choose Elite?</h2></div>
<div class="why">{''.join(f'<div>{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in WHY)}</div>
</div></section>

<section class="soft" style="padding-top:clamp(56px,7vw,90px)"><div class="wrap">
<div class="title"><em>What we do</em><h2>Spaces we create</h2></div>
<div class="tiles">{''.join(f'<a class="tile" href="{h}"><img src="{pic(img)}" alt="{esc(t)}" width="1200" height="800" loading="lazy">{concept(img)}<div><h3>{t}</h3><p>{d}</p></div></a>' for img, t, d, h in TILES)}</div>

</div></section>

<section class="who" id="about"><div class="wrap">
<div class="title"><em>Architecture-led interior execution</em><h2>Who we are</h2></div>
<p class="body">Elite Interior &amp; Groups is a Chennai commercial interior fit-out company, working since 2021. We plan every project and manage specialist teams for civil work, modular joinery, ceilings, services and finishes, building practical spaces for corporate offices, training and meeting rooms, reception and brand spaces, and amenities. Our founder, {SITE['founder']}, brings 15 years of experience in commercial fit-out projects.</p>
<div class="vals">
<div><h3>Our vision</h3><p>To be a dependable commercial interior execution partner, creating workplaces that combine purpose, comfort, durability and refined finishes.</p></div>
<div><h3>Our mission</h3><p>To turn project requirements into coordinated civil and interior work packages, backed by disciplined site execution, practical planning and consistent communication.</p></div>
<div><h3>Our values</h3><p>Functional design, quality workmanship, safety and housekeeping, cost awareness, transparent coordination and long-term client relationships.</p></div>
</div>
<a class="btn" href="#contact">Meet us</a>
</div></section>

<section id="corporate"><div class="wrap">
<div class="title"><em>What we deliver</em><h2>Corporate and commercial services</h2><p>Turnkey fit-outs of up to 20,000 sq ft and individual packages, anywhere in India, with phased and after-hours work for occupied offices.</p></div>
<div class="svcs">{svc_cards(CORP)}</div>
<p class="note">Images marked &ldquo;Design concept&rdquo; are representative visuals, not completed Elite projects.</p>
</div></section>

<section class="soft" id="projects"><div class="wrap">
<div class="title"><em>Selected work</em><h2>Our corporate projects</h2><p>Civil and interior fit-out work delivered for leading companies in Chennai.</p></div>
<div class="projs">{project_cards()}</div>
<div class="total"><b>15 years</b><span>of commercial fit-out experience behind every project, including 29,000 sq ft for NPCI and TVS</span></div>
<h3 class="sub-h">Recent corporate work</h3>
<div class="gal">{gallery()}</div>
</div></section>

<section class="cta"><img src="img/lounge.webp" alt="" width="1280" height="590" loading="lazy"><div class="wrap">
<h2>Tell us about your office or villa</h2>
<p>Share the space, the size and the date you need it ready. We reply within one working day.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:24px"><a class="btn" href="tel:{SITE['phone_raw']}">Call {SITE['phone']}</a><a class="btn light" href="{SITE['whatsapp']}">WhatsApp us</a></div>
</div></section>

<section id="villas"><div class="wrap">
<div class="title"><em>For homeowners</em><h2>Premium villa interiors</h2><p>Calm, considered rooms for villas of 3,000 sq ft and above, with joinery and finishes by specialist craftsmen we supervise on site.</p></div>
<div class="svcs plain">{cards(HOME)}</div>
<p class="note">Images marked &ldquo;Design concept&rdquo; are representative visuals, not completed Elite projects.</p>
</div></section>

<section class="soft" id="process"><div class="wrap">
<div class="title"><em>From plan to handover</em><h2>How we work</h2><p>Four clear stages, each signed off before the next begins.</p></div>
<ol class="steps">{''.join(f'<li><i>{k + 1}</i><b>{t}</b><span>{w}</span></li>' for k, (t, w) in enumerate(STEPS))}</ol>
</div></section>

<section id="contact"><div class="wrap">
<div class="title"><em>Free consultation</em><h2>Book a site visit</h2></div>
<div class="formwrap">
<img src="img/meeting-glass.webp" alt="" width="960" height="1280" loading="lazy">
<form id="enq" novalidate>
<h3>Get a free design consultation</h3>
<label>Name<input id="s-name" required autocomplete="name"></label>
<label>Mobile<input id="s-phone" type="tel" required autocomplete="tel"></label>
<label class="full chk"><input id="s-wa" type="checkbox"> You can reach me on WhatsApp</label>
<label>Email<input id="s-email" type="email" required autocomplete="email"></label>
<label>City<input id="s-city" required autocomplete="address-level2"></label>
<label class="full">Space<select id="s-type" required><option value="">Choose one</option><option>Corporate office fit-out</option><option>Civil or renovation work</option><option>Modular and joinery</option><option>Ceilings and finishes</option><option>Villa</option></select></label>
<label class="full">Message<textarea id="s-msg"></textarea></label>
<p class="full note" style="text-align:left;margin:0">We only use your details to reply to your enquiry and arrange a site visit.</p>
<div class="full"><button class="btn" type="submit">Submit</button></div>
<p class="ok" id="ok" role="status">Thank you. This is a preview, so nothing was sent. On the live site your enquiry goes to {SITE['email']}.</p>
</form>
</div>
<div class="contact" style="margin-top:48px">
<div>{icon('phone', 36)}<h3>Call or WhatsApp</h3><p><a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a></p></div>
<div>{icon('mail', 36)}<h3>Email</h3><p><a href="mailto:{SITE['email']}">{SITE['email']}</a></p></div>
<div>{icon('pin', 36)}<h3>Visit our studio</h3><p>Medavakkam, Chennai 600100<br><a href="{SITE['maps']}">Open in Google Maps</a></p></div>
</div>
</div></section>
</main>

<footer><div class="wrap">
<div class="cols">
<div><h4>{esc(SITE['name'])}</h4><p>{esc(SITE['tagline'])} Commercial fit-out, civil and modular works since 2021.</p></div>
<div><h4>Contact</h4><ul><li><a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a></li><li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li><li><a href="mailto:{SITE['support']}">{SITE['support']}</a></li></ul></div>
<div><h4>Studio</h4><p>{esc(SITE['address'])}</p><h4 style="margin-top:18px">Explore</h4><p><a href="#about">About us</a> &middot; <a href="#corporate">Services</a> &middot; <a href="#projects">Projects</a> &middot; <a href="#villas">Villas</a> &middot; <a href="#contact">Contact</a></p></div>
</div>
<div class="base"><span>&copy; 2026 {esc(SITE['name'])}</span><span>GSTIN {SITE['gst']}</span></div>
</div></footer>
<a class="wa" href="{SITE['whatsapp']}" aria-label="Chat on WhatsApp"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c.3 2 2.5 4.2 4.5 4.5l1-1.2 1.8.8c-.2 1.2-1.2 1.9-2.3 1.7C11 14.8 9.2 13 8.7 10.1c-.2-1.1.5-2.1 1.7-2.3l.8 1.8z"/></svg>WhatsApp</a>
<script>{{
const h=document.getElementById('hdr'),b=document.getElementById('menu'),n=document.getElementById('nav');
const on=()=>h.classList.toggle('solid',scrollY>40);addEventListener('scroll',on,{{passive:true}});on();
b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);h.classList.add('solid')}});
n.addEventListener('click',e=>{{if(e.target.tagName==='A'){{n.classList.remove('open');b.setAttribute('aria-expanded','false')}}}});
const f=document.getElementById('enq'),ok=document.getElementById('ok');
document.querySelectorAll('a[data-opt]').forEach(a=>a.addEventListener('click',()=>{{document.getElementById('s-type').value=a.dataset.opt;const m=document.getElementById('s-msg');if(!m.value)m.value='Enquiry about: '+a.dataset.about+'. '}}));
const links=[...n.querySelectorAll('a[href^="#"]')],secs=links.map(l=>document.querySelector(l.getAttribute('href'))).filter(Boolean);
const spy=()=>{{let cur=null;for(const sct of secs){{if(sct.getBoundingClientRect().top<120)cur=sct}}links.forEach(l=>l.classList.toggle('on',!!cur&&l.getAttribute('href')==='#'+cur.id))}};addEventListener('scroll',spy,{{passive:true}});spy();
f.addEventListener('submit',e=>{{e.preventDefault();if(!f.reportValidity())return;/* PLACEHOLDER: connect to enquiry endpoint at launch */ok.style.display='block';f.reset()}});
}}</script>
{hot}
</body>
</html>
'''
open(os.path.join(OUT, 'style.css'), 'w').write(css)

# Cache busting: stamp every local stylesheet and image link with a short hash of the file,
# so returning visitors always get the new file when its content changes.
import hashlib, re
def stamp(m):
    attr, path = m.group(1), m.group(2)
    f = os.path.join(OUT, path)
    if not os.path.exists(f):
        return m.group(0)
    h = hashlib.sha1(open(f, 'rb').read()).hexdigest()[:8]
    return f'{attr}="{path}?v={h}"'
from PIL import Image
def dims(m):
    tag = m.group(0); src = re.search(r'src="(img/[^"?]+)"', tag)
    if not src or not src.group(1).endswith('.webp'): return tag
    w, hh = Image.open(os.path.join(OUT, src.group(1))).size
    return re.sub(r'height="\d+"', f'height="{hh}"', re.sub(r'width="\d+"', f'width="{w}"', tag))
page = re.sub(r'<img [^>]+>', dims, page)
page = re.sub(r'(src|href)="((?:img/[^"?]+)|style\.css)"', stamp, page)
open(os.path.join(OUT, 'index.html'), 'w').write(page)
print('built showcase')
