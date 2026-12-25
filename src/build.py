"""Build the static site into docs/. Run: python3 src/build.py"""
import json
from html import escape as e
from pathlib import Path
from content import *

ROOT = Path(__file__).parent.parent; DOCS = ROOT / "docs"
PHOTOS = json.loads((ROOT / "src/photos.json").read_text())

def img(key, sizes="100vw", eager=False):
    if key not in PHOTOS: return f'<div class="cloth full {key}" aria-hidden="true"></div>'
    p = PHOTOS[key]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="assets/img/{key}-1600.webp" srcset="assets/img/{key}-800.webp 800w, assets/img/{key}-1600.webp {p["w"]}w" '
            f'sizes="{sizes}" width="{p["w"]}" height="{p["h"]}" alt="{e(p["alt"])}" style="object-position:{p.get("pos","50% 50%")}" {load}>')

def cap(key):
    if key not in PHOTOS: return ""
    p = PHOTOS[key]
    return f'<figcaption>{e(p["caption"])} <a href="credits.html#{key}">Photo: {e(p["author"])}</a></figcaption>'

def srcs(s): return '<p class="sources">Sources: ' + ", ".join(f'<a href="{e(u)}">{e(n)}</a>' for n, u in s) + "</p>"
def cloth(name): return f'<div class="cloth" style="background-image:url(assets/img/{name}.webp)" aria-hidden="true"></div>'

def page(file, title, desc, body, here="", script=""):
    nav = "".join(f'<a href="{u}"{" aria-current=page" if here == k else ""}>{n}</a>' for k, u, n in
                  (("heritage", "index.html#heritage", "Heritage"), ("timeline", "timeline.html", "Timeline"), ("stays", "stays.html", "Stays"), ("plan", "index.html#plan", "Plan")))
    full = title if file == "index.html" else f"{title} · Dushanbe"
    (DOCS / file).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#3a0a26">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml"><link rel="preload" href="assets/fonts/yeseva-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css"></head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="logo" href="index.html" lang="tg">Душанбе</a><nav aria-label="Main">{nav}</nav></header>
<main id="main">{body}</main>
{cloth("ikat-plum")}
<footer class="plum"><p class="logo" lang="tg">Душанбе</p>
<nav aria-label="Heritage pages">{"".join(f'<a href="{h["slug"]}.html">{h["title"]}</a>' for h in HERITAGE)}</nav>
<nav aria-label="More pages"><a href="timeline.html">History timeline</a><a href="stays.html">Places to stay</a><a href="credits.html">Photo credits</a></nav>
<p>An independent travel guide. Facts were checked in December 2026. Confirm hours and prices before you go.</p></footer>
{script}</body></html>''')

# Welcome
tiles = "".join(f'<a class="tile t{i}" href="{h["slug"]}.html">{img(h["photo"], "(max-width:700px) 100vw, 50vw")}<span class="{h["field"]}"><b>{h["title"]}</b>{h["card"]}</span></a>' for i, h in enumerate(HERITAGE))
page("index.html", "Dushanbe, the city named Monday", "A travel guide to the heritage, history and hotels of Dushanbe, capital of Tajikistan.", f'''
<section class="hero"><div class="herotext pom"><h1>Dushanbe, the city named Monday</h1>
<p>It began as a village with a Monday market. Today it is Tajikistan’s capital, with wide avenues of plane trees, a clay Buddha and mountains at the end of the street.</p>
<p class="acts"><a class="btn" href="#heritage">See the heritage</a><a class="btn line" href="timeline.html">Walk through its history</a></p></div>
{cloth("ikat-pom")}<figure>{img("city", "(max-width:900px) 100vw, 55vw", True)}{cap("city")}</figure></section>
<section class="band" id="heritage"><div class="head"><h2>Six ways into the culture</h2><p>Four are places, one is a pot of tea, and one you will find wherever people gather.</p></div><div class="tiles">{tiles}</div></section>
<section class="split saffron"><div class="pad"><h2>From clay Buddhas to glass towers</h2><p>Scroll through 17 moments in the life of the city, from Stone Age hearths to the skyline going up now. The cloth beside the story weaves itself as you go.</p><a class="btn dark" href="timeline.html">Open the timeline</a></div><figure>{img("hisor2", "(max-width:900px) 100vw, 50vw")}{cap("hisor2")}</figure></section>
<section class="split teal flip"><div class="pad"><h2>Ten places to sleep</h2><p>A rooftop pool over Rudaki Avenue, a guesthouse with a pottery workshop, or a garden hostel full of cyclists bound for the Pamirs.</p><a class="btn" href="stays.html">Choose a stay</a></div><figure>{img("avenue2", "(max-width:900px) 100vw, 50vw")}{cap("avenue2")}</figure></section>
<section class="band" id="plan"><div class="head"><h2>Plan the trip</h2></div><dl class="basics">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in BASICS)}</dl>{srcs(BASICS_SOURCES)}</section>''')

# Heritage pages
for i, h in enumerate(HERITAGE):
    n = HERITAGE[(i + 1) % len(HERITAGE)]
    secs = ""
    for t, x, ph in h["sections"]:
        ph = ph if ph in PHOTOS else None
        fig = f'<figure>{img(ph, "(max-width:900px) 100vw, 50vw")}{cap(ph)}</figure>' if ph else ""
        secs += f'<section class="{"pic" if ph else ""}"><div><h2>{t}</h2><p>{x}</p></div>{fig}</section>'
    unesco = f'<section class="saffron pad unesco"><h2>On UNESCO’s list</h2><ol>{"".join(f"<li><b>{a}</b>{b}</li>" for a, b in h["unesco"])}</ol></section>' if "unesco" in h else ""
    page(h["slug"] + ".html", h["title"], h["card"], f'''
<figure class="lead">{img(h["photo"], "100vw", True)}{cap(h["photo"])}</figure>{cloth(h["cloth"])}
<section class="title {h["field"]}"><div><h1>{h["title"]}</h1><p lang="tg" class="tj">{h["tajik"]}</p></div><p class="big">{h["lead"]}</p></section>
<ul class="facts">{"".join(f"<li><b>{a}</b>{b}</li>" for a, b in h["facts"])}</ul>
<div class="story">{secs}</div>{unesco}
<section class="band visit"><h2>Before you go</h2><dl class="basics">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in h["visit"])}</dl>{srcs(h["sources"])}</section>
<a class="next {n["field"]}" href="{n["slug"]}.html">{img(n["photo"], "40vw")}<span>Next<b>{n["title"]}</b></span></a>''', "heritage")

# Timeline
eras = "".join(f'''<article class="era {f}{"" if ph else " nopic"}" id="e{i}"><div class="txt"><h2><span class="date">{d}</span>{t}</h2><p>{x}</p>{srcs(s)}</div>{f'<figure>{img(ph, "(max-width:900px) 100vw, 45vw")}{cap(ph)}</figure>' if ph else ""}</article>''' for i, (_, d, t, x, ph, f, s) in enumerate(((*r[:4], r[4] if r[4] in PHOTOS else None, *r[5:]) for r in TIMELINE)))
rail = "".join(f'<a href="#e{i}">{r[0]}</a>' for i, r in enumerate(TIMELINE))
page("timeline.html", "History timeline", "Seventeen moments in the history of Dushanbe, from the Stone Age to today.", f'''
<div class="tl"><div class="loom" aria-hidden="true"><div class="woven"></div></div><div class="eras">
<section class="era plum intro"><div class="txt"><h1>A city, thread by thread</h1><p>Scroll down through the history of Dushanbe. The cloth at the edge is woven as you go, and the dates below let you jump.</p></div></section>{eras}</div></div>
<nav class="rail" aria-label="Timeline dates">{rail}</nav>''', "timeline", '<script src="assets/timeline.js"></script>')

# Stays
groups = ""
for name, intro, cl, items in STAYS:
    rows = "".join(f'''<li><div><h3>{e(n)}</h3><p class="addr">{a}</p></div><p>{t}</p><dl><div><dt>Best for</dt><dd>{b}</dd></div><div><dt>Price</dt><dd>{p}</dd></div></dl><a href="{e(u)}" aria-label="{l}: {e(n)}">{l}</a></li>''' for n, a, t, b, p, l, u in items)
    groups += f'<section class="stay">{cloth(cl)}<div class="pad"><h2>{name}</h2><p>{intro}</p><ul>{rows}</ul></div></section>'
page("stays.html", "Places to stay", "Hotels, a craft guesthouse and hostels in Dushanbe, with who each one suits.", f'''
<section class="title teal"><div><h1>Places to stay</h1></div><p class="big">Ten addresses, from towers with rooftop pools to garden hostels. Prices are a guide only, and move with the season.</p></section>
{groups}<section class="saffron pad areas"><h2>Which part of town?</h2><dl class="basics">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in AREAS)}</dl>
<p>Book at least three weeks ahead for Navruz in late March and for April to June.</p>{srcs([("Things To Do In Dushanbe","https://thingstodoindushanbe.com/where-to-stay/"),("Hostelz",HZ),("Booking.com",BK),("Tripadvisor","https://www.tripadvisor.com/Hotel_Review-g293964-d1176479-Reviews-Hyatt_Regency_Dushanbe-Dushanbe.html")])}</section>''', "stays")

# Credits
cr = "".join(f'<li id="{k}">{img(k, "160px")}<p><b>{e(p["caption"])}</b><a href="{e(p["url"])}">{e(p["title"])}</a> by {e(p["author"])}, <a href="{e(p["license_url"] or p["url"])}">{e(p["license"])}</a></p></li>' for k, p in PHOTOS.items())
page("credits.html", "Photo credits", "Authors and licences for the photographs on this site.", f'''
<section class="title pom"><div><h1>Photo credits</h1></div><p class="big">Thank you to the photographers who share their work on Wikimedia Commons and Unsplash.</p></section>
<section class="band"><p class="note">Every photograph has been cropped, resized and colour graded to match the site. Those changes are ours, and adapted versions of ShareAlike photographs stay under the same licence. The cloth patterns are generated for this site.</p><ul class="credits">{cr}</ul></section>''')
(DOCS / ".nojekyll").touch()
(DOCS / "assets/style.css").write_text((ROOT / "src/fonts.css").read_text() + (ROOT / "src/style.css").read_text())
(DOCS / "assets/timeline.js").write_text((ROOT / "src/timeline.js").read_text())
