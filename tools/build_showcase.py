"""Layout C ("Showcase"): image-led, card-based layout in the spirit of photo-heavy interior sites.
Full-screen hero, feature cards with icons, tall image tiles with text overlays, services grid, form.
Run: python3 tools/build_showcase.py   (writes ../site)"""
import os, shutil, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import SITE, PLACEHOLDER as P

OUT = os.path.join(HERE, '..', 'site')
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
IMGS = ['reception', 'workspace', 'villa', 'materials', 'boardroom', 'kitchen']
for f in [f'sample-{n}.svg' for n in IMGS]:
    shutil.copy(os.path.join(HERE, '..', 'dist', 'img', f), os.path.join(OUT, 'img', f))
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
    ('workspace', 'Corporate offices', 'Workstations, cabins, collaboration areas', '#corporate'),
    ('boardroom', 'Training and meeting', 'Boardrooms, training rooms, conference spaces', '#projects'),
    ('kitchen-tall', 'Premium villas', 'Homes of 3,000 sq ft and above', '#villas'),
]
CORP = [
    ('workspace', 'Commercial fit-out', 'Complete office interiors: partitions, workstations, cabins and finishes.'),
    ('npci', 'Civil and restoration', 'Masonry, waterproofing, toilet renovation and repair of existing spaces.'),
    ('wabag', 'Modular and joinery', 'Reception desks, storage, pantry units and custom furniture.'),
    ('tncd', 'Ceilings and acoustics', 'Gypsum, grid and baffle ceilings, wall cladding and acoustic panels.'),
    ('boardroom', 'Technical coordination', 'Electrical, lighting, plumbing, HVAC and life-safety works coordinated with the interior.'),
    ('guidehouse', 'Project execution', 'Site supervision, scheduling, quality checks and handover.'),
]
PROJECTS = [  # from the company portfolio; areas are as reported there
    ('tvs', 'TVS Sundram Fasteners', 'Toilet renovation and interior fit-out', '11,000'),
    ('guidehouse', 'Guidehouse', 'Training and meeting room renovation', '12,000'),
    ('npci', 'NPCI', 'Civil and interior works', '18,000'),
    ('wabag', 'WABAG', 'Modular works', '5,000'),
    ('tncd', 'TNCD', 'Ceiling works', '8,000'),
    (None, 'UST', 'Painting and finishing', '8,000'),
]
HOME = [('tv-unit', 'Living rooms and TV units'), ('kitchen', 'Modular kitchens'), ('wardrobe', 'Wardrobes and storage'),
        ('villa', 'Bedrooms'), ('kitchen-tall', 'Kitchen and utility storage'), ('materials', 'Lighting and finishes')]
GALLERY = [  # recent corporate work photos from the client, Dec 2026 (no client names)
    ('meeting-glass', 'Glass meeting room with hexagon privacy film', 'center 60%'),
    ('round-boardroom', 'Round boardroom table with wood veneer finish', 'center'),
    ('lounge', 'Breakout lounge with a feature ceiling', 'center'),
    ('marble-counter', 'Fluted marble counter, during installation', 'center'),
]
STEPS = [('Discover and measure', 'Site visit, brief and detailed measurements.'),
         ('Plan and specify', 'Layouts, materials, drawings and an itemised BOQ.'),
         ('Construct and coordinate', 'Civil, modular, ceiling and services work on one schedule.'),
         ('Review and hand over', 'Snag check, cleaning and a documented handover.')]

def svc_cards(items):
    return ''.join(f'<a class="svc" href="#contact"><img src="{pic(img)}" alt="" width="1200" height="800" loading="lazy"><span>{t}</span><small>{d}</small></a>' for img, t, d in items)

def project_cards():
    out = []
    for img, client, scope, area in PROJECTS:
        media = f'<img src="{pic(img)}" alt="{esc(client)}: {esc(scope.lower())}" width="1019" height="624" loading="lazy">' if img else f'<div class="ph"><b>{esc(client)}</b></div>'
        out.append(f'<article class="proj">{media}<div><h3>{esc(client)}</h3><p>{esc(scope)}</p><span>{area} sq ft</span></div></article>')
    return ''.join(out)

def gallery():
    return ''.join(f'<figure><img src="{pic(img)}" alt="{esc(cap)}" width="1200" height="800" loading="lazy" style="object-position:{pos}"><figcaption>{esc(cap)}</figcaption></figure>' for img, cap, pos in GALLERY)

def cards(items):
    return ''.join(f'<a class="svc" href="#contact"><img src="{pic(img)}" alt="" width="1200" height="800" loading="lazy"><span>{t}</span></a>' for img, t in items)

css = r'''
:root{color-scheme:light dark;--dark:#1E2125;--bg:light-dark(#FFFFFF,#141518);--soft:light-dark(#F4F5F7,#1C1E22);
--ink:light-dark(#22252A,#ECEBE8);--muted:light-dark(#62666E,#A8ABB2);--line:light-dark(#E4E6EA,#2D3036);--acc:#1557C0;--acc2:#0E46A3;
--sans:"Jost",system-ui,"Segoe UI",sans-serif;--serif:"Cormorant Garamond",Georgia,serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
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
.btn.light{background:#fff;color:var(--dark)}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
/* header over hero */
header{position:fixed;top:0;left:0;right:0;z-index:10;transition:background .25s}
header.solid{background:rgba(24,26,30,.96);box-shadow:0 2px 12px rgba(0,0,0,.2)}
header .wrap{display:flex;align-items:center;gap:20px;min-height:76px;color:#fff}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none}
.brand img{height:46px;width:auto}
header:not(.solid) .brand{opacity:0;pointer-events:none}
.brand{transition:opacity .25s}
.brand b{font:600 22px/1 var(--serif);letter-spacing:.06em;display:block}
.brand small{font-size:11px;letter-spacing:.08em;color:#C9CCD1;display:block}
header nav{margin-left:auto;display:flex;gap:26px}
header nav a{color:#EEE;text-decoration:none;font-size:15px;padding:10px 0}
header nav a:hover{color:#fff;box-shadow:inset 0 -2px var(--acc)}
.menu{display:none;margin-left:auto;background:none;border:1px solid rgba(255,255,255,.5);color:#fff;border-radius:4px;min-height:44px;padding:0 14px;font:inherit}
/* hero */
.hero{position:relative;min-height:min(100svh,880px);display:grid;place-items:center;text-align:center;color:#fff;padding:120px 16px 80px;overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.hero::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,16,19,.55),rgba(15,16,19,.7));z-index:-1}
.hero .wordmark{width:min(640px,84vw);height:auto;margin:0 auto;filter:drop-shadow(0 2px 12px rgba(0,0,0,.35))}
.hero h1{font-size:clamp(40px,7vw,84px);letter-spacing:.01em}
.hero .tag{font:italic 600 clamp(26px,3.4vw,38px)/1.2 var(--serif);margin:26px 0 6px}
.hero .tag::after{content:"";display:block;width:64px;height:2px;background:var(--acc);margin:16px auto 26px}
.hero p.sub{color:#D5D7DB;max-width:52ch;margin:0 auto 30px}
.hero .cap{position:absolute;left:16px;bottom:12px;font-size:12px;color:#B5B8BE}
/* why */
.why{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.why div{text-align:center;padding:36px 28px;border:1px solid var(--line);border-radius:6px;transition:transform .2s,box-shadow .2s}
.why div:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(20,24,32,.08)}
.why svg{color:var(--acc);margin:0 auto 16px}
.why h3{font-size:21px;margin-bottom:8px}
.why p{color:var(--muted);font-size:15px;margin:0}
/* tiles */
.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.tile{position:relative;display:block;border-radius:6px;overflow:hidden;color:#fff;text-decoration:none;aspect-ratio:3/4}
.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
.tile:hover img{transform:scale(1.05)}
.tile::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 35%,rgba(12,13,16,.85))}
.tile div{position:absolute;left:0;right:0;bottom:0;padding:28px;z-index:1;text-align:center}
.tile h3{font-size:30px}
.tile h3::after{content:"";display:block;width:48px;height:2px;background:var(--acc);margin:12px auto}
.tile p{margin:0;color:#D5D7DB;font-size:15px}
/* who */
.who{background:var(--dark);color:#ECEBE8;text-align:center}
.who .title h2{color:#fff}
.who p.body{max-width:70ch;margin:0 auto 28px;color:#C3C6CC}
/* services */
.svcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.svc{display:block;text-decoration:none;border-radius:6px;overflow:hidden;background:var(--bg);box-shadow:0 1px 0 var(--line),0 8px 24px rgba(20,24,32,.06)}
.svc img{aspect-ratio:3/2;object-fit:cover;width:100%;transition:transform .5s}
.svc:hover img{transform:scale(1.04)}
.svc span{display:block;padding:16px 20px 4px;font-weight:500;font-size:18px;border-top:3px solid var(--acc)}
.svc small{display:block;padding:0 20px 18px;color:var(--muted);font-size:14.5px;line-height:1.5}
.svcs.plain .svc span{padding-bottom:16px}
.sub-h{text-align:center;font-size:clamp(24px,3vw,30px);margin:clamp(48px,6vw,72px) 0 24px}
.gal{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.gal figure{margin:0;position:relative;border-radius:6px;overflow:hidden;aspect-ratio:16/10}
.gal img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.gal figure:hover img{transform:scale(1.04)}
.gal figcaption{position:absolute;left:0;right:0;bottom:0;padding:40px 18px 14px;color:#fff;font-size:15px;background:linear-gradient(180deg,transparent,rgba(12,13,16,.8))}
/* projects */
.projs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.proj{border-radius:6px;overflow:hidden;background:var(--bg);box-shadow:0 1px 0 var(--line),0 8px 24px rgba(20,24,32,.06);display:flex;flex-direction:column}
.proj img,.proj .ph{aspect-ratio:1019/624;object-fit:cover;width:100%}
.proj .ph{display:grid;place-items:center;background:var(--dark);color:#fff}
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
.vals h3{color:#fff;font-size:18px;margin-bottom:6px}
.vals p{color:#C3C6CC;font-size:15px;margin:0}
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
.cta{position:relative;color:#fff;text-align:center;overflow:hidden}
.cta>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.cta::before{content:"";position:absolute;inset:0;background:rgba(15,16,19,.72);z-index:-1}
.cta h2{font-size:clamp(30px,4vw,46px);margin-bottom:12px}
.cta p{color:#D5D7DB}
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
footer{background:#16181B;color:#A9ACB2;font-size:14px;padding:44px 0 28px}
footer .cols{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:28px}
footer a{color:#ECEBE8;text-decoration:none}
footer h4{color:#fff;font:500 16px var(--sans);margin:0 0 10px}
footer ul{list-style:none;padding:0;margin:0;display:grid;gap:6px}
footer .base{border-top:1px solid #2B2E33;margin-top:32px;padding-top:18px;display:flex;flex-wrap:wrap;gap:8px 24px;font-size:13px}
.wa{position:fixed;right:18px;bottom:18px;z-index:9;background:#1F9D55;color:#fff;text-decoration:none;border-radius:28px;min-height:52px;padding:0 20px;display:flex;align-items:center;font-weight:500;box-shadow:0 6px 20px rgba(0,0,0,.25)}
@media(max-width:900px){
 header nav{display:none;position:absolute;top:76px;left:0;right:0;background:rgba(24,26,30,.98);flex-direction:column;gap:0;padding:6px 20px 16px}
 header nav.open{display:flex}header nav a{border-bottom:1px solid #2B2E33;padding:14px 0}
 .menu{display:block}
 .why,.svcs,.projs{grid-template-columns:1fr 1fr}
 .vals,.gal{grid-template-columns:1fr}
 .tiles,.contact{grid-template-columns:1fr}
 .tile{aspect-ratio:16/10}
 .steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:28px}
 .steps li:nth-child(2)::before{display:none}
 .formwrap{grid-template-columns:1fr}.formwrap>img{aspect-ratio:16/9;height:auto}
 footer .cols{grid-template-columns:1fr}
}
@media(max-width:560px){
 .why,.svcs,.projs{grid-template-columns:1fr}
 .formwrap form{grid-template-columns:1fr}
 .steps{grid-template-columns:1fr}.steps li::before{display:none}
 .brand small{display:none}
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
<meta name="claude:search" content="One-page website preview for an interior design firm in Chennai, in an image-led style: full-screen hero, icon feature cards, tall image tiles for Corporate, Commercial and Villas, a services grid, process steps and a consultation form.">
<meta name="description" content="Turnkey corporate office interiors and premium villa interiors across India, delivered from Chennai.">
<link rel="icon" href="img/icon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/icon-180.png">
<meta name="theme-color" content="#1E2125">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,600&family=Jost:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header id="hdr"><div class="wrap">
<a class="brand" href="#top" aria-label="{esc(SITE['name'])}, back to top"><img src="img/logo-white-360.webp" width="360" height="90" alt=""></a>
<button class="menu" id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav"><a href="#about">About us</a><a href="#corporate">Services</a><a href="#projects">Projects</a><a href="#villas">Villas</a><a href="#process">Process</a><a href="#contact">Contact us</a></nav>
</div></header>

<main id="top">
<section class="hero">
<img src="img/tncd.webp" alt="" width="1019" height="624" fetchpriority="high">
<div>
<h1><img class="wordmark" src="img/logo-white-720.webp" width="720" height="180" alt="Elite Interior &amp; Groups"></h1>
<div class="tag">{SITE['tagline']}</div>
<p class="sub">Commercial fit-out, civil and modular works for corporate offices across India, from first measurement to handover.</p>
<a class="btn" href="#contact">Book a free site visit</a>
</div>
<span class="cap">TNCD reception, ceiling works by Elite</span>
</section>

<section><div class="wrap">
<div class="title"><em>One partner, many trades</em><h2>Why choose Elite?</h2></div>
<div class="why">{''.join(f'<div>{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in WHY)}</div>
</div></section>

<section class="soft" style="padding-top:clamp(56px,7vw,90px)"><div class="wrap">
<div class="title"><em>What we do</em><h2>Spaces we create</h2></div>
<div class="tiles">{''.join(f'<a class="tile" href="{h}"><img src="{pic(img)}" alt="" width="1200" height="800" loading="lazy"><div><h3>{t}</h3><p>{d}</p></div></a>' for img, t, d, h in TILES)}</div>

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
<h3 class="sub-h">Recent corporate work</h3>
<div class="gal">{gallery()}</div>
</div></section>

<section class="soft" id="projects"><div class="wrap">
<div class="title"><em>Selected work</em><h2>Our corporate projects</h2><p>Fit-out, civil, modular and ceiling work delivered for leading companies in Chennai.</p></div>
<div class="projs">{project_cards()}</div>
<div class="total"><b>62,000 sq ft</b><span>of commercial interiors delivered across these projects</span></div>
<p class="note">Areas as reported in the company portfolio.</p>
</div></section>

<section class="cta"><img src="img/boardroom.webp" alt="" width="1191" height="1684" loading="lazy"><div class="wrap">
<h2>Tell us about your office or villa</h2>
<p>Share the space, the size and the date you need it ready. We reply within one working day.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:24px"><a class="btn" href="tel:{SITE['phone_raw']}">Call {SITE['phone']}</a><a class="btn light" href="{SITE['whatsapp']}">WhatsApp us</a></div>
</div></section>

<section id="villas"><div class="wrap">
<div class="title"><em>For homeowners</em><h2>Premium villa interiors</h2><p>Calm, considered rooms for villas of 3,000 sq ft and above, with joinery and finishes by specialist craftsmen we supervise on site.</p></div>
<div class="svcs plain">{cards(HOME)}</div>
<p class="note">Bedroom and lighting images are illustrations until more villa photos are available.</p>
</div></section>

<section class="soft" id="process"><div class="wrap">
<div class="title"><em>From plan to handover</em><h2>How we work</h2><p>Four clear stages, each signed off before the next begins.</p></div>
<ol class="steps">{''.join(f'<li><i>{k + 1}</i><b>{t}</b><span>{w}</span></li>' for k, (t, w) in enumerate(STEPS))}</ol>
</div></section>

<section id="contact"><div class="wrap">
<div class="title"><em>Free consultation</em><h2>Book a site visit</h2></div>
<div class="formwrap">
<img src="img/guidehouse.webp" alt="" width="1019" height="624" loading="lazy">
<form id="enq" novalidate>
<h3>Get a free design consultation</h3>
<label>Name<input id="s-name" required autocomplete="name"></label>
<label>Mobile<input id="s-phone" type="tel" required autocomplete="tel"></label>
<label class="full chk"><input id="s-wa" type="checkbox"> You can reach me on WhatsApp</label>
<label>Email<input id="s-email" type="email" required autocomplete="email"></label>
<label>City<input id="s-city" required autocomplete="address-level2"></label>
<label class="full">Space<select id="s-type" required><option value="">Choose one</option><option>Corporate office fit-out</option><option>Civil or renovation work</option><option>Modular and joinery</option><option>Ceilings and finishes</option><option>Villa</option></select></label>
<label class="full">Message<textarea id="s-msg"></textarea></label>
<div class="full"><button class="btn" type="submit">Submit</button></div>
<p class="ok" id="ok" role="status">Thank you. This is a preview, so nothing was sent. On the live site your enquiry goes to {SITE['email']}.</p>
</form>
</div>
<div class="contact" style="margin-top:48px">
<div>{icon('person', 36)}<h3>Call or WhatsApp</h3><p><a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a></p></div>
<div>{icon('doc', 36)}<h3>Email</h3><p><a href="mailto:{SITE['email']}">{SITE['email']}</a></p></div>
<div>{icon('workshop', 36)}<h3>Visit our studio</h3><p>Medavakkam, Chennai 600100<br><a href="{SITE['maps']}">Open in Google Maps</a></p></div>
</div>
</div></section>
</main>

<footer><div class="wrap">
<div class="cols">
<div><h4>{esc(SITE['name'])}</h4><p>{esc(SITE['tagline'])} Commercial fit-out, civil and modular works since 2021.</p></div>
<div><h4>Contact</h4><ul><li><a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a></li><li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li><li><a href="mailto:{SITE['support']}">{SITE['support']}</a></li></ul></div>
<div><h4>Studio</h4><p>{esc(SITE['address'])}</p></div>
</div>
<div class="base"><span>&copy; 2026 {esc(SITE['name'])}</span><span>GSTIN {SITE['gst']}</span></div>
</div></footer>
<a class="wa" href="{SITE['whatsapp']}" aria-label="Chat on WhatsApp">WhatsApp</a>
<script>{{
const h=document.getElementById('hdr'),b=document.getElementById('menu'),n=document.getElementById('nav');
const on=()=>h.classList.toggle('solid',scrollY>40);addEventListener('scroll',on,{{passive:true}});on();
b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);h.classList.add('solid')}});
n.addEventListener('click',e=>{{if(e.target.tagName==='A'){{n.classList.remove('open');b.setAttribute('aria-expanded','false')}}}});
const f=document.getElementById('enq'),ok=document.getElementById('ok');
f.addEventListener('submit',e=>{{e.preventDefault();if(!f.reportValidity())return;/* PLACEHOLDER: connect to enquiry endpoint at launch */ok.style.display='block';f.reset()}});
}}</script>
{hot}
</body>
</html>
'''
open(os.path.join(OUT, 'index.html'), 'w').write(page)
open(os.path.join(OUT, 'style.css'), 'w').write(css)
print('built showcase')
