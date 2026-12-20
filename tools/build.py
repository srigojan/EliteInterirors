"""Builds the static site into ../dist from the content below.
Run: python3 tools/build.py
Edit the SITE and PLACEHOLDER values to update business details everywhere."""
import os, json, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist')

SITE = {
    'name': 'Elite Interior & Groups',
    'tagline': 'Vision meets execution.',
    'domain': 'https://eliteinteriorgroups.in',
    'phone': '+91 81224 10128',
    'phone_raw': '+918122410128',
    'whatsapp': 'https://wa.me/918122410128',
    'email': 'projects@eliteinteriorgroups.in',
    'support': 'support@eliteinteriorgroups.in',
    'address': 'No 39, Vishwa Tulasi Apartment, A Block, Ground Floor, 1st Main Road, United Colony, Medavakkam, Chennai 600100',
    'gst': '33CLVPM2885D1ZP',
    'founder': 'Ravintharraj Murugan',
    'maps': 'https://www.google.com/maps/search/?api=1&query=United+Colony+Medavakkam+Chennai+600100',
}

# PLACEHOLDER values: replace when the client confirms (search the code for "PLACEHOLDER").
PLACEHOLDER = {
    'warranty_joinery': '5 years',
    'warranty_works': '1 year',
    'timelines': [  # (scope, weeks on site, bar % of 16 weeks)
        ('Office, 2,000 to 5,000 sq ft', '6 to 8 weeks', 50),
        ('Office, 5,000 to 15,000 sq ft', '10 to 14 weeks', 88),
        ('Villa, full interiors', '12 to 16 weeks', 100),
    ],
    'payments': [('Design sign-off', 10), ('Material order', 50), ('Mid-execution', 30), ('Handover', 10)],
    'project': {'name': 'Corporate office fit-out, Chennai', 'stage': 3},  # stage 1-5 on the tracker
}

NAV = [('corporate.html', 'Corporate'), ('villas.html', 'Villas'), ('process.html', 'Process'),
       ('projects.html', 'Projects'), ('about.html', 'About'), ('contact.html', 'Contact')]

STEPS = [
    ('Brief and site visit', 'Day 1 to 7', 'We visit the site, measure, and listen to how your team or family uses the space.'),
    ('Concept design', 'Week 1 to 2', 'Layout options, mood boards and a first budget band.'),
    ('3D and BOQ', 'Week 2 to 3', 'Photo-real 3D views and an itemised bill of quantities you sign off.'),
    ('Workshop production', 'Parallel', 'Joinery and modular furniture made in our own workshop.'),
    ('Execution on site', '6 to 16 weeks', 'Civil, electrical, ceilings, flooring and installation, with weekly updates.'),
    ('Handover and care', 'Final week', 'Snag list closed, documents handed over, warranty starts.'),
]

def esc(s): return html.escape(s, quote=True)

def page(fname, title, desc, body, extra_head='', extra_script=''):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    head_title = SITE['name'] + ' | ' + title if fname != 'index.html' else SITE['name'] + ' | Corporate interiors and premium villas, South India'
    canon = SITE['domain'] + '/' + ('' if fname == 'index.html' else fname.replace('.html', ''))
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(head_title)}</title>
<meta name="claude:search" content="Website preview for an interior design and fit-out firm in Chennai, India: corporate offices and premium villas. Graphite and warm white pages with architectural line illustrations, a process timeline and an enquiry form.">
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="img/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="img/icon-180.png">
<meta property="og:title" content="{esc(head_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta name="theme-color" content="#1A1D22">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Jost:wght@400;500&display=swap">
<link rel="stylesheet" href="style.css">
{extra_head}
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="index.html" aria-label="{esc(SITE['name'])} home"><img src="img/logo-96.webp" width="67" height="96" alt=""><span><b>ELITE</b><small>INTERIOR &amp; GROUPS</small></span></a>
<button class="menu" id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="main" id="nav">{nav}<a class="btn" href="contact.html">Book a site visit</a></nav>
</div></header>
<main>
{body}
</main>
<section class="cta band"><div class="wrap two">
<div><h2>Planning a new office or villa?</h2><p class="lead" style="color:#BEC2C9">Tell us the space, the size and the date you need it ready. We reply within one working day.</p></div>
<div class="btns" style="align-self:center"><a class="btn" href="contact.html">Book a site visit</a><a class="btn ghost" href="tel:{SITE['phone_raw']}">Call {SITE['phone']}</a></div>
</div></section>
<footer class="site"><div class="wrap">
<div class="cols">
<div><img src="img/logo-96.webp" width="45" height="64" alt="" style="height:64px;width:auto;margin-bottom:12px"><p><b style="color:#fff">{esc(SITE['name'])}</b><br>{esc(SITE['tagline'])}</p><p>{esc(SITE['address'])}</p></div>
<div><h4>Contact</h4><ul><li><a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a></li><li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li><li><a href="{SITE['whatsapp']}">WhatsApp us</a></li><li><a href="{SITE['maps']}">Open in Google Maps</a></li></ul></div>
<div><h4>Explore</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}<li><a href="privacy.html">Privacy</a></li></ul></div>
</div>
<div class="base"><span>&copy; 2026 {esc(SITE['name'])}</span><span>GSTIN {SITE['gst']}</span><span>Serving Chennai and South India</span></div>
</div></footer>
<a class="wa" href="{SITE['whatsapp']}" aria-label="Chat on WhatsApp">WhatsApp</a>
<script>{{const b=document.getElementById('menu'),n=document.getElementById('nav');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}}</script>
{extra_script}
</body>
</html>
'''

def fig(src, alt, cap='Sample illustration, to be replaced with project photography'):
    # PLACEHOLDER image: swap src for a real photo (WebP, about 1600 px wide)
    return f'<figure><img src="img/{src}" alt="{esc(alt)}" width="1200" height="800" loading="lazy"><figcaption>{cap}</figcaption></figure>'

def steps_html(vertical=False):
    return f'<ol class="steps{" v" if vertical else ""}">' + ''.join(
        f'<li><b>{t}</b><span>{w}</span>{f"<p>{d}</p>" if vertical else ""}</li>' for t, w, d in STEPS) + '</ol>'

def tracker():
    st = PLACEHOLDER['project']['stage']
    labels = ['Survey', 'Design', 'Production', 'Execution', 'Handover']
    return ('<div class="track">' + ''.join(f'<span class="{"on" if i < st else ""}"></span>' for i in range(5)) + '</div>'
            '<div class="track-l">' + ''.join(f'<span>{l}</span>' for l in labels) + '</div>')

P = PLACEHOLDER
pages = {}

# ---------- Home ----------
schema = {
    "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": SITE['name'],
    "url": SITE['domain'], "telephone": SITE['phone_raw'], "email": SITE['email'], "slogan": SITE['tagline'],
    "address": {"@type": "PostalAddress", "streetAddress": "No 39, Vishwa Tulasi Apartment, A Block, Ground Floor, 1st Main Road, United Colony, Medavakkam",
                "addressLocality": "Chennai", "postalCode": "600100", "addressRegion": "Tamil Nadu", "addressCountry": "IN"},
    "areaServed": ["Tamil Nadu", "Karnataka", "Kerala", "Andhra Pradesh", "Telangana"],
}
pages['index.html'] = ('Home', 'Turnkey corporate office interiors and premium villa interiors across South India, designed and built by our in-house team in Chennai.', f'''
<section class="hero"><div class="wrap">
<div>
<h1>{SITE['tagline']}</h1>
<p class="lead">Turnkey corporate interiors and premium villas across South India, designed and built by our own in-house team.</p>
<div class="btns"><a class="btn" href="contact.html">Book a site visit</a><a class="btn ghost" href="corporate.html">Corporate interiors</a></div>
</div>
<figure style="margin:0"><img src="img/sample-reception.svg" alt="Illustration of an office reception with a slatted feature wall, reception desk and pendant lights" width="1200" height="800" fetchpriority="high"><figcaption>Sample illustration</figcaption></figure>
</div></section>

<section class="band"><div class="wrap">
<h2>Two kinds of space. One team that builds both.</h2>
<p class="lead">We take on projects of 2,000 sq ft and above, where planning and finish matter most.</p>
<div class="two" style="margin-top:32px">
<a class="door" href="corporate.html"><img src="img/sample-workspace.svg" alt="Illustration of an open-plan office" width="1200" height="800" loading="lazy"><div><h3>Corporate and commercial</h3><p class="muted">Offices, boardrooms, receptions, retail and showrooms, delivered turnkey with minimum disruption to your business.</p><span class="note">Sample illustration</span></div></a>
<a class="door" href="villas.html"><img src="img/sample-villa.svg" alt="Illustration of a villa living room with full-height glazing" width="1200" height="800" loading="lazy"><div><h3>Premium villas</h3><p class="muted">Design-led interiors for villas, with joinery made in our own workshop and one person accountable from brief to handover.</p><span class="note">Sample illustration</span></div></a>
</div></div></section>

<section class="band dark"><div class="wrap">
<h2>Why companies choose Elite</h2>
<div class="two" style="margin-top:28px">
<div class="point"><h3>Designed and built in-house</h3><p class="muted">Our designers, carpenters and workshop work as one team, so what you approve in 3D is what gets built.</p></div>
<div class="point"><h3>One point of contact</h3><p class="muted">A single project lead handles design, procurement, contractors and handover. You never chase five vendors.</p></div>
<div class="point"><h3>A fixed, itemised BOQ</h3><p class="muted">Every item priced before work starts. Changes are agreed in writing before they are made.</p></div>
<div class="point"><h3>Work around your business</h3><p class="muted">Phased and after-hours working for occupied offices, with weekly photo updates from site.</p></div>
</div></div></section>

<section class="band alt"><div class="wrap">
<h2>From plan to handover</h2>
<p class="lead">Six clear stages, each signed off before the next begins.</p>
{steps_html()}
<p style="margin-top:28px"><a href="process.html">See how each stage works</a></p>
</div></section>

<section class="band"><div class="wrap two">
<div><h2>On site now</h2><p class="lead">{P['project']['name']}</p><p class="muted">Follow our current project from survey to handover. We post progress photos at every stage.</p>{tracker()}<p style="margin-top:24px"><a class="btn ghost" style="color:var(--ink)" href="projects.html">Follow the project</a></p></div>
{fig('sample-materials.svg', 'Close-up of wood, stone, fabric and brushed metal finishes', 'Sample illustration of material finishes')}
</div></section>
''', f'<script type="application/ld+json">{json.dumps(schema)}</script>')

# ---------- Corporate ----------
pages['corporate.html'] = ('Corporate and commercial interiors', 'Turnkey office fit-outs, receptions, boardrooms and retail interiors across South India. In-house design and build from Chennai.', f'''
<section class="hero"><div class="wrap">
<div><h1>Offices that work as well as they look</h1>
<p class="lead">Turnkey fit-outs for corporate offices, receptions, boardrooms, retail and showrooms across South India. One team, one contract, one date you can plan around.</p>
<div class="btns"><a class="btn" href="contact.html">Request a proposal</a></div></div>
{fig('sample-workspace.svg', 'Illustration of an open-plan office with rows of workstations', 'Sample illustration')}
</div></section>

<section class="band"><div class="wrap two">
<div><h2>What we deliver</h2><p class="lead">Everything inside your four walls, from bare shell to move-in day.</p></div>
<ul class="ticks">
<li>Space planning and workstation layouts</li>
<li>Receptions, boardrooms and meeting rooms</li>
<li>Workstations, storage and modular furniture from our workshop</li>
<li>False ceilings, lighting, flooring and acoustic treatment</li>
<li>Electrical, data cabling and HVAC coordination</li>
<li>Glass partitions, doors and branding walls</li>
<li>Retail stores and showrooms</li>
<li>Turnkey project management to handover</li>
</ul>
</div></section>

<section class="band alt"><div class="wrap">
<h2>Typical timelines on site</h2>
<p class="lead">After design sign-off. Your exact plan is fixed in the BOQ.</p>
<table style="margin-top:20px"><thead><tr><th>Scope</th><th>On site</th><th style="width:40%"></th></tr></thead><tbody>
{''.join(f'<tr><td>{s}</td><td>{w}</td><td><div class="bar" style="width:{p}%"></div></td></tr>' for s, w, p in P['timelines'])}
</tbody></table>
<p class="note" style="margin-top:12px">Placeholder timelines until confirmed.</p>
</div></section>

<section class="band"><div class="wrap two">
<div><h2>Keeping your business running</h2><p class="muted">Most of our corporate clients stay open while we work. We plan for it from day one.</p></div>
<div>
<details open><summary>Can you work while our office is occupied?</summary><p>Yes. We phase the work floor by floor or zone by zone, and schedule noisy work after hours or at weekends.</p></details>
<details><summary>Which cities do you cover?</summary><p>Chennai and the rest of South India, including Bengaluru, Hyderabad, Coimbatore and Kochi.</p></details>
<details><summary>What is the smallest project you take on?</summary><p>Offices of 2,000 sq ft and above.</p></details>
<details><summary>Who will we deal with?</summary><p>One project lead, from the first site visit to handover.</p></details>
</div></div></section>
''')

# ---------- Villas ----------
pages['villas.html'] = ('Premium villa interiors', 'Design-led interiors for premium villas of 2,000 sq ft and above, with joinery made in our own Chennai workshop.', f'''
<section class="hero"><div class="wrap">
<div><h1>Villas, designed around how you live</h1>
<p class="lead">For premium villas of 2,000 sq ft and above. Calm, considered rooms, with joinery made in our own workshop and finished on site by our own team.</p>
<div class="btns"><a class="btn" href="contact.html">Book a design consultation</a></div></div>
{fig('sample-villa.svg', 'Illustration of a villa living room with full-height glazing and a sofa', 'Sample illustration')}
</div></section>

<section class="band"><div class="wrap three">
<div class="point"><h3>Design first</h3><p class="muted">We start with how your family uses each room, then shape layout, light and storage around it.</p></div>
<div class="point"><h3>Made by our hands</h3><p class="muted">Wardrobes, kitchens, panelling and furniture built in our workshop, so quality is ours to control.</p></div>
<div class="point"><h3>With your architect</h3><p class="muted">We work alongside your architect and builder, from early drawings or once the shell is ready.</p></div>
</div></section>

<section class="band alt"><div class="wrap two">
<div><h2>What is included</h2><p class="lead">Full interiors, or the rooms that matter most to you.</p></div>
<ul class="ticks">
<li>Living, dining and family rooms</li>
<li>Kitchens and utility areas</li>
<li>Bedrooms, wardrobes and dressing rooms</li>
<li>Home offices and libraries</li>
<li>Lighting design, ceilings and wall finishes</li>
<li>Loose furniture, rugs and soft furnishings</li>
</ul>
</div></section>

<section class="band"><div class="wrap two">
{fig('sample-materials.svg', 'Close-up of wood, stone, fabric and brushed metal finishes', 'Sample illustration of material finishes')}
<div><h2>Materials you can touch first</h2><p class="muted">Before anything is made, you choose finishes from real samples: veneers, laminates, stone, fabrics and hardware. No surprises at handover.</p><p><a class="btn" href="contact.html">Book a design consultation</a></p></div>
</div></section>
''')

# ---------- Process ----------
pages['process.html'] = ('Our process', 'How Elite Interior & Groups delivers: brief, concept, 3D and BOQ, workshop production, execution and handover, with warranty and payment milestones.', f'''
<section class="hero"><div class="wrap">
<div><h1>From plan to handover, in six clear stages</h1>
<p class="lead">Each stage ends with something you can see and sign off. Nothing moves forward without your approval.</p></div>
{fig('sample-reception.svg', 'Illustration of an office reception', 'Sample illustration')}
</div></section>

<section class="band"><div class="wrap two">
<div><h2>How it works</h2><p class="muted">Timings shown are for a typical 2,000 to 5,000 sq ft office. Larger spaces and villas take longer on site.</p><p class="note">Placeholder timings until confirmed.</p></div>
{steps_html(True)}
</div></section>

<section class="band alt"><div class="wrap two">
<div><h2>Warranty</h2>
<ul class="ticks"><li><b>{P['warranty_joinery']}</b> on joinery and modular furniture made in our workshop</li><li><b>{P['warranty_works']}</b> on civil, electrical and plumbing workmanship</li><li>Brand warranties on fittings and appliances passed on to you</li></ul>
<p class="note" style="margin-top:12px">Placeholder warranty terms until confirmed.</p></div>
<div><h2>Payment milestones</h2>
<table><tbody>{''.join(f'<tr><td>{s}</td><td style="width:48%"><div class="bar" style="width:{p*2}%"></div></td><td style="width:56px">{p}%</td></tr>' for s, p in P['payments'])}</tbody></table>
<p class="note" style="margin-top:12px">Placeholder milestones until confirmed.</p></div>
</div></section>
''')

# ---------- Projects ----------
pages['projects.html'] = ('Projects', 'Follow our current corporate fit-out in Chennai from survey to handover, and see design concepts from the Elite studio.', f'''
<section class="hero"><div class="wrap">
<div><h1>Work in progress, shown openly</h1>
<p class="lead">We are a new studio with an experienced team. Rather than borrowed photos, we show our current project as it happens.</p></div>
{fig('sample-workspace.svg', 'Illustration of an open-plan office', 'Sample illustration')}
</div></section>

<section class="band"><div class="wrap">
<h2>{P['project']['name']}</h2>
<p class="lead">Turnkey office fit-out. Progress updated at every stage.</p>
{tracker()}
<div class="three" style="margin-top:40px">
{fig('sample-reception.svg', 'Reception concept', 'Concept: reception (sample illustration)')}
{fig('sample-workspace.svg', 'Workspace concept', 'Concept: open workspace (sample illustration)')}
{fig('sample-materials.svg', 'Selected finishes', 'Selected finishes (sample illustration)')}
</div>
<p class="note" style="margin-top:20px">Site photos will replace these illustrations as the project progresses.</p>
</div></section>

<section class="band alt"><div class="wrap two">
<div><h2>Studio concepts</h2><p class="muted">Design studies that show how we think about space. Every image on this site is labelled as a concept, in progress or completed.</p></div>
{fig('sample-villa.svg', 'Villa living room concept', 'Concept: villa living room (sample illustration)')}
</div></section>
''')

# ---------- About ----------
pages['about.html'] = ('About us', f'Elite Interior & Groups is a Chennai interior design and fit-out firm founded by {SITE["founder"]}, with 10 years of industry experience and an in-house team.', f'''
<section class="hero"><div class="wrap">
<div><h1>A new name, built on ten years of craft</h1>
<p class="lead">Elite Interior &amp; Groups was founded in Chennai by {SITE['founder']} after a decade of delivering interiors at leading firms in the industry.</p></div>
{fig('sample-materials.svg', 'Close-up of finishes', 'Sample illustration')}
</div></section>

<section class="band"><div class="wrap two">
<div><h2>{SITE['founder']}</h2><p class="muted">Founder and Director</p>
<p>Ravintharraj has spent ten years in interior design and fit-out, working across several firms on offices, commercial spaces and homes. He started Elite Interior &amp; Groups to offer what he believes clients deserve: one accountable team that designs and builds, with honest pricing and work finished to the last detail.</p></div>
<div><figure style="margin:0"><div style="aspect-ratio:4/5;background:var(--alt);border-radius:6px;display:grid;place-items:center;color:var(--muted)">Founder photo</div><figcaption>Photo to be added</figcaption></figure></div>
</div></section>

<section class="band alt"><div class="wrap">
<h2>What we stand for</h2>
<div class="three" style="margin-top:28px">
<div class="point"><h3>Ownership</h3><p class="muted">Our own designers, carpenters and workshop. When something needs fixing, it is ours to fix.</p></div>
<div class="point"><h3>Clarity</h3><p class="muted">Itemised BOQs, written change approvals and weekly updates. You always know where the project stands.</p></div>
<div class="point"><h3>Finish</h3><p class="muted">Premium is in the details: alignments, joints, edges and light. We sweat them.</p></div>
</div></div></section>
''')

# ---------- Contact ----------
hot = '''<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>'''
form_js = '''<script>{const f=document.getElementById('enq'),ok=document.getElementById('ok');f.addEventListener('submit',e=>{e.preventDefault();if(!f.reportValidity())return;/* PLACEHOLDER: connect to the enquiry endpoint (Cloudflare Pages Function) at launch */ok.style.display='block';f.reset();ok.scrollIntoView({block:'nearest'})})}</script>'''
pages['contact.html'] = ('Contact', 'Book a site visit or design consultation with Elite Interior & Groups, Medavakkam, Chennai. Call, WhatsApp or send an enquiry.', f'''
<section class="band"><div class="wrap two">
<div>
<h1>Book a site visit</h1>
<p class="lead">Tell us about your space. We reply within one working day.</p>
<form id="enq" novalidate>
<label>Name<input id="f-name" name="name" required autocomplete="name"></label>
<label>Company (if any)<input id="f-company" name="company" autocomplete="organization"></label>
<label>Phone<input id="f-phone" name="phone" type="tel" required autocomplete="tel"></label>
<label>Email<input id="f-email" name="email" type="email" required autocomplete="email"></label>
<label>Space type<select id="f-type" name="type" required><option value="">Choose one</option><option>Corporate office</option><option>Retail or showroom</option><option>Villa</option><option>Other commercial</option></select></label>
<label>City<input id="f-city" name="city" required autocomplete="address-level2"></label>
<label>Area<select id="f-size" name="size" required><option value="">Choose one</option><option>2,000 to 5,000 sq ft</option><option>5,000 to 15,000 sq ft</option><option>Above 15,000 sq ft</option></select></label>
<label>When do you need it ready?<select id="f-when" name="when"><option value="">Choose one</option><option>Within 3 months</option><option>3 to 6 months</option><option>Later or not sure</option></select></label>
<label class="full">Tell us about the project<textarea id="f-msg" name="message"></textarea></label>
<div class="full"><button class="btn" type="submit">Send enquiry</button></div>
<p class="note full">By sending this form you agree to be contacted about your enquiry. See our <a href="privacy.html">privacy notice</a>.</p>
</form>
<p class="ok" id="ok" role="status">Thank you. This is a preview, so nothing was sent. On the live site your enquiry will go to {SITE['email']}.</p>
</div>
<div>
<ul class="contact-list" style="margin-top:12px">
<li><small>Phone</small><a href="tel:{SITE['phone_raw']}">{SITE['phone']}</a></li>
<li><small>WhatsApp</small><a href="{SITE['whatsapp']}">Chat on WhatsApp ({SITE['phone']})</a></li>
<li><small>Email</small><a href="mailto:{SITE['email']}">{SITE['email']}</a></li>
<li><small>Existing clients</small><a href="mailto:{SITE['support']}">{SITE['support']}</a></li>
<li><small>Studio</small>{esc(SITE['address'])}<br><a href="{SITE['maps']}">Open in Google Maps</a></li>
<li><small>Hours</small>Monday to Saturday, 9:30 am to 6:30 pm</li>
</ul>
<p class="note" style="margin-top:16px">Office hours are a placeholder until confirmed.</p>
</div>
</div></section>
''', '', form_js + hot)

# ---------- Privacy ----------
pages['privacy.html'] = ('Privacy notice', 'How Elite Interior & Groups uses the details you share through this website.', f'''
<section class="band"><div class="wrap" style="max-width:820px">
<h1>Privacy notice</h1>
<p class="note">Draft for review before launch.</p>
<p>{esc(SITE['name'])} collects the details you enter in our enquiry form (name, company, phone, email, city and project details) only to respond to your enquiry and to prepare a proposal.</p>
<p>We do not sell or share your details with third parties for marketing. Enquiries are stored in our business email account and deleted when no longer needed.</p>
<p>This site uses cookie-free analytics to count visits. It does not use advertising cookies.</p>
<p>To see, correct or delete the details we hold about you, write to <a href="mailto:{SITE['support']}">{SITE['support']}</a>.</p>
</div></section>
''')

for fname, (title, desc, body, *rest) in pages.items():
    extra_head = rest[0] if len(rest) > 0 else ''
    extra_script = rest[1] if len(rest) > 1 else ''
    with open(os.path.join(OUT, fname), 'w') as f:
        f.write(page(fname, title, desc, body, extra_head, extra_script))

urls = ''.join(f'<url><loc>{SITE["domain"]}/{"" if p == "index.html" else p.replace(".html", "")}</loc></url>' for p in pages)
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE["domain"]}/sitemap.xml\n')
print('built', len(pages), 'pages')
