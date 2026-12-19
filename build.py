"""Turns content.py into the website. Run:  python build.py   (needs: pip install pillow)"""
import datetime, html, json, os, re
from PIL import Image
from content import *

os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://mayankkonduri.github.io'
TODAY = datetime.date.today().isoformat()
SAME = [GH, LINKEDIN, ORCID]
e = html.escape
TRACE = open('trace.svg', encoding='utf-8').read()
TERM = open('term.js', encoding='utf-8').read()
SHOWJS = open('show.js', encoding='utf-8').read()
NAVJS = ("{const nav=(performance.getEntriesByType('navigation')[0]||{}).type,go=y=>addEventListener('load',()=>setTimeout(()=>scrollTo({top:y,behavior:'instant'}),0)),drop=()=>history.replaceState(null,'',location.pathname+location.search),inProject=/\\/projects\\//.test(location.pathname);"
         "/*R*/if(nav==='reload'){history.scrollRestoration='manual';if(location.hash){drop();go(0)}}else if(!inProject){try{if(sessionStorage.backHome){sessionStorage.removeItem('backHome');history.scrollRestoration='manual';if(location.hash)drop();go(+sessionStorage.homeY||0)}}catch(e){}}/*E*/"
         "addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');try{if(!inProject&&/(^|\\/)projects\\//.test(h)){sessionStorage.homeY=scrollY;history.scrollRestoration='auto'}else if(inProject&&/^(\\.\\.\\/)+(#[\\w-]*)?$/.test(h))sessionStorage.backHome='1'}catch(e){}},true);"
         "const clean=()=>{const t=location.hash&&document.getElementById(location.hash.slice(1));if(location.hash&&!(t&&t.classList.contains('pg')))drop()};addEventListener('hashchange',()=>setTimeout(clean,0));addEventListener('load',()=>setTimeout(clean,0))}")

# Slideshow on each project page, in this order (from the first design to the result).
# 'main' is the project's main picture; the other names are pictures from its list in content.py.
ORDER = {
    'maven': ['maven-steps.jpg', 'maven-breadboard.jpg', 'maven-board.jpg', 'maven-hand.jpg', 'maven-app-1.jpg', 'maven-app-2.jpg', 'yc-ticket.jpg', 'main'],
    'read-the-room': ['room-system.jpg', 'room-playground.jpg', 'demo-walk.jpg', 'main', 'room-speed.jpg', 'room-ratings.jpg'],
    'brain-tumor-simulation': ['main', 'poster-tumor-2024.jpg', 'mayank-siam-2024.jpg', 'poster-tumor.jpg'],
    'excel-with-dell': ['dell-problem.jpg', 'dell-signal.jpg', 'dell-risk.jpg', 'dell-chatbot.jpg', 'main', 'dell-impact.jpg'],
    'neural-network-geometry': ['poster-relu.jpg', 'mayank-sciml-2025.jpg'],
    'lupus-biomarkers': ['lupus-overview.jpg', 'main', 'lupus-network.jpg', 'lupus-databases.jpg'],
    'satellite-signals': ['sat-blocks.jpg', 'main', 'sat-filter.jpg', 'sat-song1.jpg', 'sat-lowpass.jpg', 'sat-recovered.jpg'],
}
# Home page cards that use a different picture than the project page: slug -> (picture, description).
CARD = {'lupus-biomarkers': ('card-lupus-network.jpg', 'Network diagram linking proteins, demographics and clinical measures in lupus patients'),
        'chip-test-agent': ('card-chip-agent.jpg', 'Diagram of the agent: the language model talks to agent.py, which calls tools.py and analyze.py on the local test data and writes a report')}

# Project pages whose main picture plays a video stored with the site: slug -> file in video/.
VIDEO = {'embedded-systems': 'embedded-final-lab.mp4'}
VIDJS = "{const f=document.currentScript.previousElementSibling,b=f.querySelector('.play'),v=f.querySelector('video');b.onclick=()=>{v.hidden=false;b.remove();v.focus();v.play().catch(()=>{})}}"


def video(slug, name, pic, alt, r):
    return (f'<figure class="main vid"><button type="button" class="play" aria-label="Play the video: {e(name)}">{im(pic, alt, r, False)}<span class="pi" aria-hidden="true"></span></button>'
            f'<video src="{r}video/{VIDEO[slug]}" controls playsinline preload="none" poster="{r}img/{pic}" hidden></video></figure><script>{VIDJS}</script>')


# Project pages that show no picture at the top (the picture is still used on the home page card).
NOPIC = {'chip-test-agent'}

# Caption for each project's main picture when it is part of a slideshow.
MAINCAP = {
    'maven': 'The finished MAVEN',
    'read-the-room': 'Stopping to look at it: the robot says hello',
    'brain-tumor-simulation': 'From brain scans to a predicted tumor',
    'excel-with-dell': 'Our dashboard flagged a product about two months before people noticed',
    'neural-network-geometry': 'The data we tested the networks on',
    'satellite-signals': 'The received signal: three songs on different carrier frequencies, all mixed together',
    'lupus-biomarkers': 'Test results and the proteins that mattered most',
}


def slideshow(slug, name, pic, alt, pics, r):
    all_pics = {p: (q, c) for p, q, c in pics}
    if 'main' in ORDER[slug]:   # leave 'main' out of ORDER to keep the main picture for the home page card only
        all_pics['main'] = (alt, MAINCAP[slug])
    order = ORDER[slug]
    assert sorted(order) == sorted(all_pics), slug
    slides = ''.join(f'<figure class="slide"><div class="pic">{im(pic if p == "main" else p, all_pics[p][0], r, k > 0)}</div><figcaption>{all_pics[p][1]}</figcaption></figure>' for k, p in enumerate(order))
    segs = ''.join(f'<button type="button" aria-label="Picture {k + 1} of {len(order)}: {e(all_pics[p][1])}"><i></i></button>' for k, p in enumerate(order))
    return (f'<div class="show" role="region" aria-roledescription="carousel" aria-label="{e(name)} pictures"><div class="slides">{slides}</div>'
            f'<div class="ctl">{segs}</div></div>')


def a(name, url):
    rel = ' rel="me"' if url in SAME else ''
    return f'<a href="{e(url)}"{rel}>{name}</a>'


def im(name, alt, r='', lazy=True):
    w, h = Image.open('img/' + name).size
    return f'<img src="{r}img/{name}" width="{w}" height="{h}" alt="{e(alt)}"{" loading=lazy" if lazy else ""}>'


def tbar(folder, name):
    """A code-editor title bar such as ~/research/papers.bib."""
    return f'<div class="tb wtb" aria-hidden="true"><span>~/<span class="pj">{folder}</span></span><b>{name}</b><i></i></div>'


def vstack(*pics):
    """Photos stacked one above the other, each in an editor window with its caption."""
    return '<div class="vstack">' + ''.join(f'<figure><div class="win">{tbar("research/", p.replace("mayank-", ""))}{im(p, a)}</div><figcaption>{c}</figcaption></figure>' for p, a, c in pics) + '</div>'


def duo(*pics):
    """Photos side by side at the same height: each column is as wide as its photo's shape needs."""
    cols = ' '.join(f'{(lambda w, h: w / h)(*Image.open("img/" + p).size):.3f}fr' for p, _, _ in pics)
    return f'<div class="duo" style="grid-template-columns:{cols}">' + ''.join(f'<figure>{im(p, a)}<figcaption>{c}</figcaption></figure>' for p, a, c in pics) + '</div>'


def fit(name):
    return ' class="fit"' if name.startswith(('room-', 'tumor', 'satellite', 'lupus', 'relu', 'card-chip')) else ''


def page(path, title, desc, body, img, ld):
    r = '../' * path.count('/')
    canon = f'{URL}/{path}'
    data = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ''
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Mayank Konduri">
<link rel="canonical" href="{canon}">{'' if SHOW_IN_SEARCH else '<meta name="robots" content="noindex, nofollow">'}
<meta name="theme-color" content="#bf5700">
<meta property="og:type" content="{'profile' if path == '' else 'article'}"><meta property="og:site_name" content="Mayank Konduri">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{URL}/img/{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&amp;family=Space+Grotesk:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="{r}styles.css">
<script>{NAVJS}</script>
{data}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="in"><a class="me" href="{r or './'}">Mayank Konduri</a><nav aria-label="Main"><a href="{r}#projects">Projects</a><a href="{r}#research">Research</a><a href="{r}#experience">Experience</a><a href="{r}#awards">Awards</a></nav></div></header>
<main id="main">
{body}
</main>
<footer id="contact"><div class="in"><h2>Say hello</h2>{''.join(a(n, u) for n, u in LINKS)}</div><div class="edge" aria-hidden="true">{'<i></i>' * 11}</div></footer>
</body>
</html>
'''
    os.makedirs(path or '.', exist_ok=True)
    open(path + 'index.html', 'w', encoding='utf-8', newline='\n').write(doc)


PERSON = {
    '@type': 'Person', '@id': URL + '/#person', 'name': 'Mayank Konduri',
    'alternateName': ['Venkata Naga Mayank Konduri', 'Mayank V Konduri'], 'url': URL + '/',
    'image': URL + '/img/mayank-konduri.jpg', 'description': DESC, 'jobTitle': 'Electrical and Computer Engineering Student',
    'affiliation': {'@type': 'CollegeOrUniversity', 'name': 'The University of Texas at Austin', 'url': 'https://www.utexas.edu'},
    'knowsAbout': ['Electrical Engineering', 'Computer Engineering', 'Robotics', 'Embedded Systems', 'Machine Learning', 'Semiconductor Testing'],
    'sameAs': SAME}

def card(p):
    slug = p[0]
    pic, alt = CARD.get(slug, (p[4], p[5]))
    tags, stack = STACK[slug]
    return (f'<article data-tags="{' '.join(tags)}"><a href="projects/{slug}/"><div class="tb" aria-hidden="true"><span>~/<span class="pj">projects/</span></span><b>{slug}</b><i></i></div>'
            f'<div class="im{' fit' if fit(pic) else ''}">{im(pic, alt)}</div><div class="tx"><h3>{p[1]}</h3><strong>{p[2]}</strong><p>{p[3]}</p>'
            f'<ul class="stack" aria-label="Built with">{''.join(f'<li>{x}</li>' for x in stack)}</ul></div></a></article>')


cards = ''.join(card(p) for p in PROJECTS)
PNAME = {p[0]: p[1] for p in PROJECTS}


def job(l, t, w, d, x):
    s = JOBLINK.get(l)
    title = f'<a href="projects/{s}/">{t}</a>' if s else t
    cd = f'<a class="cdl" href="projects/{s}/" aria-label="Open the {e(PNAME[s])} project">cd <span class="cdp">~/projects/</span>{s}</a>' if s else ''
    return f'<li>{im("logo-" + l + ".png", "")}<div><h3>{title}</h3><b>{w}</b><time>{d}</time><ul class="pts">{"".join(f"<li>{keep(p)}</li>" for p in x)}</ul>{cd}</div></li>'


jobs = lambda rows: ''.join(job(*r) for r in rows)
def keep(t):
    """Keep hyphenated words (Post-Silicon) and initials (M. Konduri) from breaking across lines."""
    return re.sub(r'\b([A-Z])\. ', '\\1.\u00a0', re.sub(r'(\w+(?:-\w+)+)', r'<span class="nw">\1</span>', t))


papers = ''.join(f'<li><b><span class="ref">[{k}]</span>{a(keep(t), u) if u else keep(t)}</b>{keep(w)}<ul class="stack ptags">{''.join(f'<li>{x}</li>' for x in tags)}{'<li class="br" aria-hidden="true"></li>' if links else ''}{''.join(f'<li class="lkc"><a href="{e(lu)}">{ln}</a></li>' for ln, lu in links)}</ul></li>' for k, (t, w, u, tags, links) in enumerate(PAPERS, 1))
CERTFILE = {'amd': 'amd-rocm.pdf', 'nvidia': 'nvidia-ai-infra.pdf', 'aws': 'aws-cloud.pdf', 'autodesk': 'autocad-user.pdf', 'oracle': 'oracle-java.pdf'}


def cert(k, t, w, u):
    who, when = w.rsplit(', ', 1)
    check = f'<a class="cdl" href="{e(u)}" aria-label="Verify the {e(t)} certificate">verify</a>' if u else ''
    return (f'<article>{tbar("certs/", CERTFILE[k])}{im("cert-" + k + ".jpg", t + " certificate")}<div class="ci">{im("logo-" + k + ".png", "")}'
            f'<p><b>{t}</b>{who}<span class="cdate">{when}</span>{check}</p></div></article>')


certs = ''.join(cert(*c) for c in CERTS)

# The Résumé button: the PDF, or a pop-up with RESUME_NOTE while the résumé is down (RESUME_ON in content.py).
MAILTO = dict(LINKS)['Email']
if RESUME_ON:
    assert os.path.exists('Mayank-Konduri-Resume.pdf'), 'RESUME_ON is True: put the résumé in this folder as Mayank-Konduri-Resume.pdf first'
    CVLINK, CVNOTE = '<a href="Mayank-Konduri-Resume.pdf" id="cv">Résumé</a>', ''
else:
    note = e(RESUME_NOTE).replace('{email}', f'<a href="{MAILTO}?subject=R%C3%A9sum%C3%A9%20request">{MAILTO[7:]}</a>')
    CVLINK = f'<a href="{MAILTO}?subject=R%C3%A9sum%C3%A9%20request" id="cv" aria-haspopup="dialog">Résumé</a>'
    CVNOTE = (f'<dialog id="cvnote" aria-labelledby="cvmsg">{tbar("", "Mayank-Konduri-Resume.pdf")}<div class="cvb">'
              f'<p class="cmd" aria-hidden="true">open resume.pdf</p><p id="cvmsg" class="note">{note}</p>'
              f'<form method="dialog"><button autofocus>OK</button></form></div></dialog>'
              '<script>(()=>{const a=document.getElementById("cv"),d=document.getElementById("cvnote");if(!d.showModal)return;'
              'a.addEventListener("click",v=>{v.preventDefault();d.showModal()});d.addEventListener("click",v=>{if(v.target===d)d.close()})})()</script>')

HOME = f'''<section class="hero">{TRACE}<div class="in"><div class="txt"><div class="term"><div class="bar" aria-hidden="true">mayank@utaustin: ~</div><div class="scr" id="scr"><p class="cmd" aria-hidden="true">whoami</p><h1>Mayank Konduri</h1><p class="cmd" aria-hidden="true">cat about.txt</p><p class="bio">{BIO}</p><div id="log" role="log"></div><form hidden><i></i><input aria-label="Type a command" placeholder="&nbsp;type help, press Enter" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="go"></form></div></div><div class="go"><a href="#projects">See my projects</a>{CVLINK}</div></div><div class="side"><div class="ic">{im('mayank-konduri.jpg', 'Mayank Konduri in a navy suit', lazy=False)}<p>ECE Honors + Robotics Honors<br>UT Austin, class of 2028</p></div><div class="soc"><a href="{GH_PROFILE}" rel="me"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>GitHub</a><a href="{LINKEDIN}" rel="me"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>LinkedIn</a></div></div></div></section>{CVNOTE}
<script>
{TERM}</script>
<section class="gold" aria-label="Highlights"><div class="in"><ul><li><b>Selected out of 30K</b>applicants to accelerate MAVEN at YC Startup School; awarded <strong>$25K</strong> in compute</li><li><b>3rd nationwide</b>in the Excel with Dell program</li><li><b>1 of 50</b>chosen for Texas Robotics Honors</li><li><b>5 national conferences</b>chosen to present my academic research</li></ul></div></section>
<section class="light" id="projects"><div class="in"><h2>Things I've built</h2><div class="g">{cards}</div></div></section>
<section class="dark" id="research"><div class="in"><h2>Research</h2><div class="two rs">{vstack(('mayank-siam-2024.jpg', 'Mayank Konduri beside his research poster at a SIAM meeting', '2024 SIAM meeting, Baylor University'), ('mayank-sciml-2025.jpg', 'Mayank Konduri standing beside his research poster at the SciML workshop', '2025 SciML workshop, UT Austin'))}<div><h3>Papers</h3><div class="win pw">{tbar('research/', 'papers.bib')}<ul class="papers">{papers}</ul></div></div></div><h3>Posters</h3><div class="posters"><a href="projects/neural-network-geometry/"><div class="win">{tbar('posters/', 'neural-collapse-relu.png')}{im('poster-relu.jpg', 'Poster: Neural Collapse in ReLU Networks through Cone Geometry')}</div><span>Neural Collapse in ReLU Networks through Cone Geometry</span></a><a href="projects/brain-tumor-simulation/"><div class="win">{tbar('posters/', 'deep-learning-pdes.png')}{im('poster-tumor.jpg', 'Poster: Model-Constrained Deep Learning for Parameter Estimation in Semi-Linear Parabolic PDEs')}</div><span>Model-Constrained Deep Learning for Parameter Estimation in Semi-Linear Parabolic PDEs</span></a></div></div></section>
<section class="light" id="experience"><div class="in two wide"><div><h2>Experience</h2><div class="win lw">{tbar('', 'experience.log')}<ul class="jobs">{jobs(JOBS)}</ul></div></div><div><h2>Education</h2><div class="win lw">{tbar('', 'education.md')}<ul class="jobs plain">{jobs(SCHOOL)}</ul></div><h2 class="sub" id="skills">Skills</h2><div class="win lw">{tbar('', 'skills.yaml')}<dl class="yaml">{''.join(f'<dt>{k.lower()}</dt><dd>{v}</dd>' for k, v in SKILLS)}</dl></div></div></div></section>
<section class="dark" id="awards"><div class="in"><h2>Awards</h2><ul class="aw">{''.join(f'<li><time>{y}</time><div><h3>{t}</h3>{x}</div></li>' for y, t, x in AWARDS)}</ul></div></section>
<section class="light" id="certifications"><div class="in"><h2>Certifications</h2><div class="certs">{certs}</div></div></section>
<section class="about"><div class="in"><h2>How do you say my name?</h2><p>My-unk Cone-doo-ree. My full name is Venkata Naga Mayank Konduri, so you may see that on some of my work.</p></div></section>'''

page('', 'Mayank Konduri | ECE and Robotics Honors at UT Austin', DESC, HOME, 'og.png', {
    '@context': 'https://schema.org', '@graph': [
        {'@type': 'ProfilePage', '@id': URL + '/#page', 'url': URL + '/', 'name': 'Mayank Konduri', 'dateModified': TODAY, 'mainEntity': {'@id': URL + '/#person'}},
        PERSON, {'@type': 'WebSite', 'url': URL + '/', 'name': 'Mayank Konduri', 'author': {'@id': URL + '/#person'}}]})

for k, (slug, name, tag, short, pic, alt, when, who, text, pics, links) in enumerate(PROJECTS):
    r, nxt = '../../', PROJECTS[(k + 1) % len(PROJECTS)]
    top = video(slug, name, pic, alt, r) if slug in VIDEO else '' if slug in NOPIC else slideshow(slug, name, pic, alt, pics, r) if pics else f'<figure class="main">{im(pic, alt, r, False)}</figure>'
    buttons = ''.join(f'<a class="btn" href="{e(u if u.startswith(("http", "mailto:")) else r + u)}">{n}</a>' for n, u in links)
    page(f'projects/{slug}/', f'{name}: {tag} | Mayank Konduri', short, f'''<article class="proj"><div class="top"><div class="in"><p class="path"><a href="{r}" aria-label="Home">~</a>/<a href="{r}#projects">projects</a>/{slug}</p><h1>{name}</h1><p class="lead">{tag}</p>{f'<p class="full">{keep(SUBTITLE[slug])}</p>' if slug in SUBTITLE else ''}</div></div>
<div class="light"><div class="in">{top}<div class="body"><aside><dl><dt>When</dt><dd>{when}</dd><dt>Who</dt><dd>{who}</dd></dl>{buttons}</aside><div class="words">{text}</div></div><p class="next">Next project: <a href="{r}projects/{nxt[0]}/">{nxt[1]}</a></p></div></div>{f"<script>{chr(10)}{SHOWJS}</script>" if pics else ""}</article>''', pic, {
        '@context': 'https://schema.org', '@type': 'CreativeWork', 'name': name, 'headline': f'{name}: {tag}', 'description': short,
        'url': f'{URL}/projects/{slug}/', 'image': f'{URL}/img/{pic}', 'author': {'@type': 'Person', '@id': URL + '/#person', 'name': 'Mayank Konduri', 'url': URL + '/'}})

page('gone/', 'Page not found | Mayank Konduri', 'This page does not exist.', '<article class="proj"><div class="top"><div class="in"><h1>Page not found</h1><p class="lead">That page has moved or never existed. <a href="/">Go to the home page</a>.</p></div></div></article>', 'og.png', None)
missing = open('gone/index.html', encoding='utf-8').read().replace('../', '/').replace(f'<link rel="canonical" href="{URL}/gone/">', '<meta name="robots" content="noindex">' if SHOW_IN_SEARCH else '')
open('404.html', 'w', encoding='utf-8', newline='\n').write(missing)
os.remove('gone/index.html'); os.rmdir('gone')

urls = [''] + [f'projects/{p[0]}/' for p in PROJECTS]
if SHOW_IN_SEARCH:
    open('sitemap.xml', 'w', newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{URL}/{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    open('robots.txt', 'w', newline='\n').write(f'User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n')
else:
    # Hidden from search: pages stay readable (so crawlers can see their noindex tag),
    # files are off limits, and there is no sitemap. The share picture stays allowed.
    if os.path.exists('sitemap.xml'): os.remove('sitemap.xml')
    open('robots.txt', 'w', newline='\n').write('User-agent: *\nDisallow: /img/\nDisallow: /docs/\nDisallow: /video/\nDisallow: /*.pdf$\nAllow: /img/og.png\n')
open('.nojekyll', 'w').close()
print('built', len(urls), 'pages')
