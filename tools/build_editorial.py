"""Layout B ("Editorial"): one long page with a fixed side rail, split sections and a Gantt-style process.
Run: python3 tools/build_editorial.py   (writes ../variants/editorial)"""
import os, shutil, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import SITE, PLACEHOLDER as P  # re-uses the single source of business details

OUT = os.path.join(HERE, '..', 'variants', 'editorial')
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
for f in ['logo-96.webp', 'logo-192.webp', 'icon-32.png', 'icon-180.png']:
    shutil.copy(os.path.join(HERE, '..', 'dist', 'img', f), os.path.join(OUT, 'img', f))
for f in ['sample-reception.svg', 'sample-workspace.svg', 'sample-villa.svg', 'sample-materials.svg']:
    shutil.copy(os.path.join(HERE, '..', 'variants', 'white', 'img', f), os.path.join(OUT, 'img', f))
esc = lambda s: html.escape(s, quote=True)

SERVICES = [
    ('Office fit-outs', 'Workstations, cabins, collaboration zones and breakout areas, from bare shell to move-in.'),
    ('Receptions and boardrooms', 'The rooms clients and investors remember. Joinery, lighting and acoustics to match.'),
    ('Retail and showrooms', 'Fixtures, display and lighting that sell the product, built to your brand standards.'),
    ('Villa interiors', 'Living spaces, kitchens, bedrooms and wardrobes for villas of 2,000 sq ft and above.'),
    ('Joinery and modular furniture', 'Made in our own workshop, so finish and timing stay in our hands.'),
    ('Turnkey project management', 'Civil, electrical, HVAC coordination, ceilings and flooring under one contract.'),
]
# PLACEHOLDER schedule for a 2,000 to 5,000 sq ft office: (stage, start week, end week)
GANTT = [('Brief and site visit', 0, 1), ('Concept design', 1, 2), ('3D and BOQ sign-off', 2, 3),
         ('Workshop production', 3, 9), ('Execution on site', 3, 11), ('Handover and care', 11, 12)]
WEEKS = 12

rail_links = [('#work', 'What we do'), ('#services', 'Services'), ('#process', 'Process'),
              ('#studio', 'On site now'), ('#about', 'About'), ('#contact', 'Contact')]

css = r'''
:root{color-scheme:light dark;--rail:#1C1E22;--bg:light-dark(#EFEBE4,#141518);--paper:light-dark(#F8F6F2,#1B1D21);
--ink:light-dark(#1C1E22,#ECE8E1);--muted:light-dark(#62625F,#A8A59E);--line:light-dark(#D6D0C5,#2E3036);--acc:#3F6FD8;
--serif:"Cormorant Garamond",Georgia,serif;--sans:"Jost",system-ui,"Segoe UI",sans-serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:24px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 var(--sans);overflow-x:clip}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--serif);font-weight:600;line-height:1.04;margin:0}
p{margin:0 0 1em;max-width:62ch}
.rail{position:fixed;inset:0 auto 0 0;width:260px;background:var(--rail);color:#E9E6E0;display:flex;flex-direction:column;padding:32px 28px;z-index:5}
.rail .logo{display:flex;flex-direction:column;align-items:flex-start;gap:14px;text-decoration:none}
.rail .logo img{height:88px;width:auto}
.rail .logo b{font:600 26px/1 var(--serif);letter-spacing:.06em}
.rail .logo small{display:block;font-size:12px;letter-spacing:.08em;color:#A9ADB4;margin-top:4px}
.rail nav{display:grid;margin-top:44px}
.rail nav a{text-decoration:none;color:#C9CCD1;padding:10px 0;border-bottom:1px solid #2D3036;font-size:15px}
.rail nav a:hover,.rail nav a.on{color:#fff;padding-left:8px;border-left:2px solid var(--acc)}
.rail .foot{margin-top:auto;font-size:14px;color:#A9ADB4}
.rail .foot a{display:block;color:#fff;text-decoration:none;margin-top:4px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border-radius:2px;background:var(--acc);color:#fff;text-decoration:none;font:500 16px var(--sans);border:0;cursor:pointer}
.btn:hover{background:#3360C4}
.btn.line{background:none;color:inherit;box-shadow:inset 0 0 0 1px currentColor}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
main{margin-left:260px}
section{padding:clamp(56px,8vw,112px) clamp(20px,5vw,72px);border-bottom:1px solid var(--line)}
.kicker{font-size:15px;color:var(--muted);margin-bottom:18px}
/* hero */
.hero{padding-bottom:0}
.hero h1{font-size:clamp(52px,8.5vw,124px);max-width:11ch}
.hero .sub{display:flex;flex-wrap:wrap;justify-content:space-between;gap:24px;align-items:flex-end;margin:36px 0 48px}
.hero .sub p{font-size:20px;color:var(--muted);margin:0;max-width:44ch}
.pano{margin:0 calc(-1 * clamp(20px,5vw,72px));}
.pano img{width:100%;aspect-ratio:21/8;object-fit:cover}
.cap{font-size:13px;color:var(--muted);padding:8px clamp(20px,5vw,72px) 0}
/* split */
.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px;padding:0;background:var(--line)}
.split article{background:var(--paper);padding:clamp(28px,4vw,56px)}
.split article img{margin:0 0 28px;aspect-ratio:4/3;object-fit:cover;width:100%}
.split h2{font-size:clamp(32px,3.6vw,48px);margin-bottom:14px}
.split .meta{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:14px;color:var(--muted);margin:18px 0 24px}
/* services index */
.svc{list-style:none;padding:0;margin:40px 0 0;border-top:1px solid var(--ink)}
.svc li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;padding:26px 0;border-bottom:1px solid var(--line);align-items:baseline}
.svc h3{font-size:clamp(26px,3vw,38px)}
.svc p{margin:0;color:var(--muted)}
.head2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:end}
.head2 h2{font-size:clamp(38px,5vw,64px)}
/* gantt */
.gantt{margin-top:44px}
.g-row{display:grid;grid-template-columns:220px minmax(0,1fr);gap:16px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line)}
.g-row b{font-weight:500;font-size:16px}
.g-track{position:relative;height:22px;background:repeating-linear-gradient(90deg,transparent 0 calc(100%/12 - 1px),var(--line) calc(100%/12 - 1px) calc(100%/12))}
.g-bar{position:absolute;top:3px;bottom:3px;background:var(--acc);border-radius:2px}
.g-bar.w{background:var(--ink);opacity:.75}
.g-axis{display:grid;grid-template-columns:220px minmax(0,1fr);gap:16px;font-size:13px;color:var(--muted);padding-top:8px}
.g-axis div{display:flex;justify-content:space-between}
.facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:48px}
.facts div{border-top:2px solid var(--ink);padding-top:14px}
.facts b{display:block;font:600 30px/1.1 var(--serif);margin-bottom:6px}
.facts span{color:var(--muted);font-size:15px}
.note{font-size:13px;color:var(--muted)}
/* studio */
.studio{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center}
.track{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin:28px 0 8px}
.track i{height:6px;background:var(--line)}.track i.on{background:var(--acc)}
.track-l{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;font-size:12px;color:var(--muted)}
/* about */
.about{background:var(--rail);color:#E9E6E0;border:0}
.about .head2 p{color:#B5B8BE}
.about .cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px;margin-top:48px}
.about h3{font-size:28px;margin-bottom:8px}
.about .cols p{color:#B5B8BE}
/* contact */
.contact{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(24px,4vw,64px)}
.contact h2{font-size:clamp(38px,5vw,64px);margin-bottom:18px}
form{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:28px}
label{display:grid;gap:6px;font-size:14px;font-weight:500}
input,select,textarea{font:inherit;font-size:16px;padding:12px 0;min-height:48px;border:0;border-bottom:1px solid var(--muted);background:transparent;color:var(--ink);border-radius:0}
textarea{min-height:96px;resize:vertical}
.full{grid-column:1/-1}
.ok{display:none;padding:14px 16px;background:var(--paper);border-left:3px solid var(--acc);margin-top:16px}
dl{margin:0;display:grid;gap:0}
dl div{padding:16px 0;border-bottom:1px solid var(--line)}
dt{font-size:13px;color:var(--muted)}dd{margin:2px 0 0}
footer{margin-left:260px;padding:28px clamp(20px,5vw,72px);font-size:13px;color:var(--muted);display:flex;flex-wrap:wrap;gap:8px 24px}
.wa{position:fixed;right:18px;bottom:18px;z-index:9;background:#1F9D55;color:#fff;text-decoration:none;border-radius:28px;min-height:52px;padding:0 20px;display:flex;align-items:center;font-weight:500;box-shadow:0 6px 20px rgba(0,0,0,.25)}
@media(max-width:1000px){
 .rail{position:sticky;top:0;inset:auto;width:auto;flex-direction:row;align-items:center;padding:10px 16px;gap:12px}
 .rail .logo{flex-direction:row;align-items:center;gap:10px}.rail .logo img{height:48px}.rail .logo b{font-size:20px}
 .rail nav,.rail .foot{display:none}
 .rail .btn{margin-left:auto;min-height:44px;padding:0 16px}
 main,footer{margin-left:0}
}
@media(min-width:1001px){.rail .btn{margin-top:28px}}
@media(max-width:760px){
 .split,.head2,.svc li,.studio,.contact,.about .cols,.facts{grid-template-columns:1fr}
 .g-row,.g-axis{grid-template-columns:1fr}.g-axis>span{display:none}
 form{grid-template-columns:1fr}
 .rail .logo small{display:none}
}
@media(prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
'''

def g_rows():
    rows = ''
    for name, a, b in GANTT:
        cls = ' w' if 'Workshop' in name else ''
        rows += f'<div class="g-row"><b>{name}</b><div class="g-track"><span class="g-bar{cls}" style="left:{a / WEEKS * 100:.2f}%;width:{(b - a) / WEEKS * 100:.2f}%"></span></div></div>'
    axis = ''.join(f'<span>{w}</span>' for w in range(0, WEEKS + 1, 2))
    return rows + f'<div class="g-axis"><span></span><div>{axis}</div></div><p class="note" style="margin-top:6px">Weeks, for a typical 2,000 to 5,000 sq ft office. Placeholder schedule until confirmed. Workshop production runs alongside site work.</p>'

st = P['project']['stage']
track = '<div class="track">' + ''.join(f'<i class="{"on" if i < st else ""}"></i>' for i in range(5)) + '</div><div class="track-l">' + ''.join(f'<span>{l}</span>' for l in ['Survey', 'Design', 'Production', 'Execution', 'Handover']) + '</div>'

hot = '''<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>'''

page = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(SITE['name'])} | Corporate interiors and premium villas, South India</title>
<meta name="claude:search" content="One-page website preview for an interior design and fit-out firm in Chennai. Editorial layout with a dark side rail, large serif headings on warm stone, a services index, a week-by-week process chart and an enquiry form.">
<meta name="description" content="Turnkey corporate office interiors and premium villa interiors across South India, designed and built by our in-house team in Chennai.">
<link rel="icon" href="img/icon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/icon-180.png">
<meta name="theme-color" content="#1C1E22">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Jost:wght@400;500&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<aside class="rail">
<a class="logo" href="#top" aria-label="{esc(SITE['name'])}, back to top"><img src="img/logo-192.webp" width="135" height="192" alt=""><span><b>ELITE</b><small>INTERIOR &amp; GROUPS</small></span></a>
<nav aria-label="Sections">{''.join(f'<a href="{h}">{t}</a>' for h, t in rail_links)}</nav>
<a class="btn" href="#contact">Book a site visit</a>
<div class="foot">Medavakkam, Chennai<a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a><a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
</aside>
<main id="top">

<section class="hero">
<div class="kicker">Corporate interiors and premium villas, South India</div>
<h1>{SITE['tagline']}</h1>
<div class="sub"><p>One in-house team that designs, makes and builds, from the first site visit to the day you move in.</p><div><a class="btn" href="#contact">Book a site visit</a></div></div>
<figure class="pano" style="margin-bottom:0"><img src="img/sample-reception.svg" alt="Illustration of an office reception with slatted feature wall and pendant lights" width="1200" height="800" fetchpriority="high"></figure>
<div class="cap">Sample illustration, to be replaced with project photography</div>
<div style="height:clamp(40px,6vw,72px)"></div>
</section>

<section class="split" id="work">
<article>
<img src="img/sample-workspace.svg" alt="Illustration of an open-plan office" width="1200" height="800" loading="lazy">
<div class="kicker">For companies</div>
<h2>Corporate and commercial</h2>
<div class="meta"><span>Offices</span><span>Boardrooms</span><span>Retail and showrooms</span><span>From 2,000 sq ft</span></div>
<p>Turnkey fit-outs planned around your business, with phased and after-hours work for occupied offices and one project lead from start to finish.</p>
<a class="btn line" href="#contact">Request a proposal</a>
</article>
<article>
<img src="img/sample-villa.svg" alt="Illustration of a villa living room with full-height glazing" width="1200" height="800" loading="lazy">
<div class="kicker">For homeowners</div>
<h2>Premium villas</h2>
<div class="meta"><span>Full interiors</span><span>Kitchens and wardrobes</span><span>With your architect</span><span>From 2,000 sq ft</span></div>
<p>Calm, considered rooms with joinery made in our own workshop. You choose every finish from real samples before anything is made.</p>
<a class="btn line" href="#contact">Book a design consultation</a>
</article>
</section>

<section id="services">
<div class="head2"><h2>Everything inside your four walls</h2><p class="kicker" style="margin:0">Design, workshop and site teams under one roof, so what you approve is what gets built.</p></div>
<ul class="svc">{''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in SERVICES)}</ul>
</section>

<section id="process">
<div class="head2"><h2>Twelve weeks, plan to handover</h2><p class="kicker" style="margin:0">Each stage ends with something you can see and sign off. Nothing moves forward without your approval.</p></div>
<div class="gantt">{g_rows()}</div>
<div class="facts">
<div><b>{P['warranty_joinery']}</b><span>Warranty on workshop joinery and modular furniture</span></div>
<div><b>{P['warranty_works']}</b><span>Warranty on civil, electrical and plumbing work</span></div>
<div><b>{' / '.join(str(p) for _, p in P['payments'])}</b><span>Payment milestones (%): design, materials, mid-execution, handover</span></div>
</div>
<p class="note" style="margin-top:14px">Warranty and payment terms are placeholders until confirmed.</p>
</section>

<section id="studio">
<div class="studio">
<figure style="margin:0"><img src="img/sample-materials.svg" alt="Close-up of wood, stone, fabric and brushed metal finishes" width="1200" height="800" loading="lazy"><figcaption class="note" style="margin-top:8px">Sample illustration of selected finishes</figcaption></figure>
<div><div class="kicker">On site now</div><h2 style="font-size:clamp(32px,4vw,52px)">{P['project']['name']}</h2>{track}<p style="margin-top:24px">We are a new studio with an experienced team. Instead of borrowed photos, we share our current project at every stage, from survey to handover.</p></div>
</div>
</section>

<section class="about" id="about">
<div class="head2"><h2>Ten years of craft, a new name</h2><p>Founded in Chennai by {SITE['founder']}, after a decade delivering interiors at firms across the industry.</p></div>
<div class="cols">
<div><h3>Ownership</h3><p>Our own designers, carpenters and workshop. When something needs fixing, it is ours to fix.</p></div>
<div><h3>Clarity</h3><p>An itemised BOQ, written change approvals and weekly photo updates from site.</p></div>
<div><h3>Finish</h3><p>Alignments, joints, edges and light. Premium lives in the details, and we sweat them.</p></div>
</div>
</section>

<section id="contact">
<div class="contact">
<div>
<h2>Tell us about your space</h2>
<p class="kicker">We reply within one working day.</p>
<form id="enq" novalidate>
<label>Name<input id="e-name" required autocomplete="name"></label>
<label>Company<input id="e-company" autocomplete="organization"></label>
<label>Phone<input id="e-phone" type="tel" required autocomplete="tel"></label>
<label>Email<input id="e-email" type="email" required autocomplete="email"></label>
<label>Space<select id="e-type" required><option value="">Choose one</option><option>Corporate office</option><option>Retail or showroom</option><option>Villa</option><option>Other commercial</option></select></label>
<label>Area<select id="e-size" required><option value="">Choose one</option><option>2,000 to 5,000 sq ft</option><option>5,000 to 15,000 sq ft</option><option>Above 15,000 sq ft</option></select></label>
<label class="full">City<input id="e-city" required autocomplete="address-level2"></label>
<label class="full">About the project<textarea id="e-msg"></textarea></label>
<div class="full"><button class="btn" type="submit">Send enquiry</button></div>
</form>
<p class="ok" id="ok" role="status">Thank you. This is a preview, so nothing was sent. On the live site your enquiry goes to {SITE['email']}.</p>
</div>
<dl>
<div><dt>Phone</dt><dd><a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a></dd></div>
<div><dt>WhatsApp</dt><dd><a href="{SITE['whatsapp']}">Chat on WhatsApp</a></dd></div>
<div><dt>Email</dt><dd><a href="mailto:{SITE['email']}">{SITE['email']}</a></dd></div>
<div><dt>Existing clients</dt><dd><a href="mailto:{SITE['support']}">{SITE['support']}</a></dd></div>
<div><dt>Studio</dt><dd>{esc(SITE['address'])}<br><a href="{SITE['maps']}">Open in Google Maps</a></dd></div>
</dl>
</div>
</section>
</main>
<footer><span>&copy; 2026 {esc(SITE['name'])}</span><span>GSTIN {SITE['gst']}</span><span>Serving Chennai and South India</span></footer>
<a class="wa" href="{SITE['whatsapp']}" aria-label="Chat on WhatsApp">WhatsApp</a>
<script>{{
const f=document.getElementById('enq'),ok=document.getElementById('ok');
f.addEventListener('submit',e=>{{e.preventDefault();if(!f.reportValidity())return;/* PLACEHOLDER: connect to enquiry endpoint at launch */ok.style.display='block';f.reset()}});
const links=[...document.querySelectorAll('.rail nav a')],secs=links.map(a=>document.querySelector(a.getAttribute('href')));
const io=new IntersectionObserver(es=>{{for(const e of es)if(e.isIntersecting){{const i=secs.indexOf(e.target);links.forEach((a,j)=>a.classList.toggle('on',j===i))}}}},{{rootMargin:'-45% 0px -50% 0px'}});
secs.forEach(s=>s&&io.observe(s));
}}</script>
{hot}
</body>
</html>
'''
open(os.path.join(OUT, 'index.html'), 'w').write(page)
open(os.path.join(OUT, 'style.css'), 'w').write(css)
print('built editorial')
