"""Clearpath Advisory site generator. Edit content here, run `python build.py`, commit the HTML."""
import pathlib, re

ROOT = pathlib.Path(__file__).parent
CAL = "https://calendly.com/verbeterjezaken-info"
BASE = "https://funnelbricks.github.io/clearpath-advisory/"  # change when the own domain goes live
TEL, TEL_TXT = "+31683826581", "06 83 82 65 81"
WA = "https://wa.me/31683826581"
MAIL = "info@verbeterjezaken.nl"  # ponytail: swap to the Clearpath domain once it exists
LINKEDIN = "https://www.linkedin.com/in/peter-van-ooijen/"
VER = "dev"  # set in __main__ from a css/js hash (cache-busting)

NAV = [("index", "Home"), ("diensten", "Diensten"), ("aanpak", "Aanpak"), ("over", "Over Peter"), ("contact", "Contact")]

# Logo = outlined vector rebuilt from the client's reference by brand/build_logo.py; wordmark follows currentColor.
LOGO_SVG = (ROOT / "img" / "clearpath-logo.svg").read_text(encoding="utf-8").replace('fill="#162a3f"', 'fill="currentColor"').replace(
    'role="img" aria-label="Clearpath Advisory"', 'class="lockup" aria-hidden="true"')
LOGO = f'<a class="logo" href="index.html" aria-label="Clearpath Advisory, naar home">{LOGO_SVG}</a>'


def icon(name):
    return f'<i class="ph ph-{name}" aria-hidden="true"></i>'


def pill(label, href, cls=""):
    return f'<a class="pill {cls}" href="{href}"><span>{label}</span><b>{icon("arrow-up-right")}</b></a>'


KENNIS = pill("Kennismaken", "contact.html#plannen")


LDJSON = '<script type="application/ld+json">' + __import__("json").dumps({
    "@context": "https://schema.org", "@type": "ProfessionalService", "name": "Clearpath Advisory",
    "description": "Commerciële en financiële regie voor het mkb.", "url": BASE, "logo": BASE + "img/clearpath-logo.svg", "image": BASE + "img/og.jpg",
    "telephone": TEL, "email": MAIL, "areaServed": "NL", "founder": {"@type": "Person", "name": "Peter van Ooijen", "jobTitle": "Certified Financial Planner (CFP)", "sameAs": LINKEDIN},
    "address": {"@type": "PostalAddress", "streetAddress": "Merel 46", "addressLocality": "Bodegraven", "addressCountry": "NL"}, "sameAs": [LINKEDIN],
}, ensure_ascii=False) + "</script>"


def page(slug, title, desc, body):
    url = BASE if slug == "index" else f"{BASE}{slug}.html"
    links = "".join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in NAV)
    return f"""<!doctype html><html lang="nl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Clearpath Advisory"><meta property="og:locale" content="nl_NL">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b2526">
<link rel="icon" href="img/clearpath-mark.svg">
<link rel="preload" href="fonts/switzer-500.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/switzer-400.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>{LDJSON if slug == "index" else ""}<script>document.documentElement.classList.add('js');try{{if(localStorage.lang==="en")document.documentElement.classList.add("tr-wait")}}catch(e){{}}</script></head><body>
<div class="frame">
<header class="nav"><div class="bar">{LOGO}<nav class="links" id="menu">{links}</nav>
<div class="nav-r"><div class="langw notranslate" data-lang><button class="lang" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Taal / Language"><i class="ph ph-globe-simple" aria-hidden="true"></i></button><div class="lang-menu" role="menu"><p>Taal · Language</p><button type="button" role="menuitemradio" data-set="nl"><svg viewBox="0 0 30 20" aria-hidden="true"><path fill="#ae1c28" d="M0 0h30v7H0z"/><path fill="#fff" d="M0 7h30v6H0z"/><path fill="#21468b" d="M0 13h30v7H0z"/></svg><span>Nederlands<small>Nederland</small></span><i class="ph ph-check" aria-hidden="true"></i></button><button type="button" role="menuitemradio" data-set="en"><svg viewBox="0 0 60 40" aria-hidden="true"><path fill="#012169" d="M0 0h60v40H0z"/><path stroke="#fff" stroke-width="8" d="M0 0l60 40M60 0L0 40"/><path stroke="#c8102e" stroke-width="3" d="M0 0l60 40M60 0L0 40"/><path stroke="#fff" stroke-width="12" d="M30 0v40M0 20h60"/><path stroke="#c8102e" stroke-width="7" d="M30 0v40M0 20h60"/></svg><span>English<small>United Kingdom</small></span><i class="ph ph-check" aria-hidden="true"></i></button></div></div>
{pill("Kennismaken", "contact.html#plannen", "sm")}
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></div></div></header>
<main>{body}</main>
<footer class="site-foot" data-dark>
<div class="wrap foot-cta"><p class="foot-big">Waar laat jij omzet liggen? <em>Laten we het onderzoeken.</em></p>{pill("Kennismaken", "contact.html#plannen")}</div>
<div class="wrap foot">
<div class="foot-brand">{LOGO}<p>Commerciële en financiële regie voor het mkb. Projecten met een duidelijk begin, eind en meetbaar resultaat.</p>
<div class="soc"><a href="{LINKEDIN}" rel="noopener" target="_blank" aria-label="LinkedIn">{icon('linkedin-logo')}</a><a href="{WA}" rel="noopener" target="_blank" aria-label="WhatsApp">{icon('whatsapp-logo')}</a><a href="mailto:{MAIL}" aria-label="E-mail">{icon('envelope-simple')}</a></div></div>
<nav aria-label="Footer"><p class="fh">Pagina's</p>{"".join(f'<a href="{s}.html">{t}</a>' for s, t in NAV)}</nav>
<div><p class="fh">Diensten</p><a href="diensten.html#regie">Commerciële regie</a><a href="diensten.html#klanten">Nieuwe klanten vinden</a><a href="diensten.html#financieel">Commercieel en financieel</a></div>
<div><p class="fh">Contact</p><a href="tel:{TEL}">{TEL_TXT}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="{LINKEDIN}" rel="noopener" target="_blank">Peter van Ooijen</a><p class="addr">Merel 46<br>Bodegraven</p></div>
</div>
<div class="wrap legal"><span>&copy; {YEAR} Clearpath Advisory · KvK 61308692</span>
<nav class="legal-links" aria-label="Juridisch">{"".join(f'<a href="{s}.html">{LEGAL[s][0]}</a>' for s in LEGAL)}<button type="button" data-cookie-open>Cookies</button></nav>
<a class="powered" href="https://funnelbricks.com" rel="noopener" target="_blank">Powered by <img src="img/funnelbricks.svg" alt="" width="18" height="18"><b>Funnelbricks</b></a></div></footer>
</div>
<div class="cookie" data-cookie role="dialog" aria-label="Cookies" hidden><p><b>Cookies</b> Deze site gebruikt zelf geen tracking. Alleen de online agenda (Calendly) plaatst cookies, en die laden we pas na jouw akkoord. <a href="privacy.html">Privacyverklaring</a></p><div><button type="button" class="cbtn" data-consent="no">Weigeren</button><button type="button" class="cbtn on" data-consent="yes">Akkoord</button></div></div>
<script src="js/en.js?v={VER}" defer></script><script src="js/site.js?v={VER}" defer></script></body></html>"""


def head(eyebrow, h1, lead):
    """Dark page header shared by inner pages."""
    return f"""<section class="hero hero-sm" data-dark><div class="hero-bg"><img src="img/hero-pad.webp" alt="" aria-hidden="true"></div>
<div class="wrap hero-in"><div class="hero-txt"><p class="eyebrow">/ {eyebrow}</p><h1 data-split>{h1}</h1><p class="lead">{lead}</p></div></div></section>"""


CTA = ""  # the dark footer carries the closing call to action

# Product-style panels: hairline rows, mono indices, no icon tiles or bubbly chips.
GRID = "".join(f'<line x1="0" x2="320" y1="{y}" y2="{y}"/>' for y in (14, 52, 90, 128))
CHART = f"""<svg class="chart" viewBox="0 0 320 140" aria-hidden="true"><g class="grid">{GRID}</g>
<path class="s1" pathLength="1" d="M0 112C40 108 70 98 110 92S180 80 220 70 290 54 320 50"/>
<path class="s2" pathLength="1" d="M0 122C40 120 70 114 110 104S180 76 220 58 290 30 320 22"/><circle class="end" cx="320" cy="22" r="4"/></svg>
<p class="legend"><span class="k1">Omzet</span><span class="k2">Rendement</span><span class="note">Illustratief</span></p>"""


def panel(title, status, body, cls="", live=False):
    return f'<div class="ui {cls}"{" data-feed" if live else ""}><p class="ui-h"><span>{title}</span><em class="st{" live" if live else ""}">{status}</em></p>{body}</div>'


def rows(items):
    return '<ol class="rows">' + "".join(f'<li><span class="n">{i + 1:02d}</span><span>{t}</span></li>' for i, t in enumerate(items)) + "</ol>"


def checks(items):
    tick = '<svg viewBox="0 0 16 16" aria-hidden="true"><path pathLength="1" d="M3 8.5l3.2 3L13 4.5"/></svg>'
    return '<ul class="checks">' + "".join(f'<li style="--i:{i}">{tick}<span><b>{a}</b>{b}</span></li>' for i, (a, b) in enumerate(items)) + "</ul>"


UI_REGIE = panel("Commerciële regie", "Op koers", checks([("Focus", "Energie naar kansen die renderen"), ("Structuur", "Een salesproces dat staat"), ("Regie", "Zonder dat alles op jou rust")]))
UI_KLANT = panel("Marktsignalen", "Live", rows(["Bedrijf breidt uit", "Nieuwe investering", "Nieuwe behoefte", "Gesprek met de juiste beslisser"]), live=True)
UI_FIN = panel("Wat groei oplevert", "Rendement", CHART)

HERKEN = [
    ("Je bent nog altijd de belangrijkste verkoper", "in je eigen bedrijf."),
    ("Omzet komt vooral van bestaande klanten,", "terwijl nieuwe business uitblijft."),
    ("Veel energie gaat naar kansen", "die uiteindelijk weinig opleveren."),
    ("Je salesmensen vallen tegen,", "of je vindt de juiste niet."),
    ("Je omzet groeit,", "maar het rendement blijft achter."),
]

SLIDES = [
    ("regie", "Commerciële regie", "compass", "Focus, structuur en regie.", "Zonder dat alles op jou rust.",
     "Wanneer resultaten achterblijven ontbreekt het meestal aan focus, structuur en regie. Ik breng scherp in beeld waar het knelt en zorg dat het structureel verbetert.",
     ["Focus", "Structuur", "Regie"], "werksessie", UI_REGIE),
    ("klanten", "Nieuwe klanten vinden", "binoculars", "Eerder aan tafel.", "Bij de juiste beslissers.",
     "Bedrijven groeien, investeren, breiden uit of krijgen nieuwe behoeften. Juist daar ontstaan kansen. Ik kwalificeer ze en benader de juiste beslissers met een concrete aanleiding.",
     ["Marktsignalen", "Kwalificatie", "Beslissers"], "gesprek", UI_KLANT),
    ("financieel", "Commercieel en financieel", "chart-line-up", "Omzet is waar het begint.", "Niet waar het ophoudt.",
     "Vaak gaat een commercieel vraagstuk dieper: marges, financiering, strategische keuzes of de toekomst van de onderneming. Ook dan blijf ik betrokken gesprekspartner.",
     ["Marges", "Financiering", "Strategie"], "boardroom", UI_FIN),
]


def slide(i, s):
    key, name, _, h1, h2, txt, chips, img, ui = s
    return f"""<div class="slide{' on' if i == 0 else ''}" role="tabpanel" aria-label="{name}">
<div class="slide-txt"><p class="mono">{i + 1:02d} · {name}</p><h3>{h1} <em>{h2}</em></h3><p>{txt}</p>
<div class="chips">{"".join(f'<span>{x}</span>' for x in chips)}</div>
<a class="arrow" href="diensten.html#{key}">Meer over {name.lower()} {icon('arrow-right')}</a></div>
<div class="slide-vis"><img src="img/{img}.webp" alt="">{ui}</div></div>"""


TABS = f"""<div class="tabs" role="tablist">{"".join(f'<button role="tab" aria-selected="{str(i == 0).lower()}" class="tab{" on" if i == 0 else ""}">{icon(s[2])}<span>{s[1]}</span></button>' for i, s in enumerate(SLIDES))}</div>
<div class="slides">{"".join(slide(i, s) for i, s in enumerate(SLIDES))}</div>
<div class="tab-ctl"><span class="mono"><b data-cur>01</b> / {len(SLIDES):02d}</span><span><button class="round" data-pause aria-label="Pauzeren">{icon('pause')}{icon('play')}</button><button class="round" data-prev aria-label="Vorige">{icon('arrow-left')}</button><button class="round" data-next aria-label="Volgende">{icon('arrow-right')}</button></span></div>"""

WORDS = ["Focus", "Structuur", "Regie", "Rendement", "Rust", "Waarde", "Nieuwe klanten", "Scherp in beeld"]
MARQ = f'<div class="marq" aria-hidden="true"><div>{"".join(f"<span>{w}</span>" for w in WORDS * 2)}</div></div>'

STEPS = [
    ("handshake", "Kennismaken", "We bespreken waar je staat en waar je omzet laat liggen."),
    ("magnifying-glass", "Scherp in beeld", "Waarom blijven resultaten achter? De vraag achter de vraag."),
    ("path", "Afgebakend project", "Duidelijk begin, duidelijk eind, meetbaar resultaat."),
    ("key", "Overdragen", "Wat we samen opbouwen, blijft werken als ik vertrek."),
]

FLOWLINE = '<svg class="flowline" viewBox="0 0 100 1000" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M52 0C40 120 66 220 58 330S30 520 46 640 70 820 50 1000"/></svg>'

HOME = f"""
<section class="hero" data-dark><div class="hero-bg"><img src="img/hero-pad.webp" alt="" aria-hidden="true" fetchpriority="high"></div>
<div class="wrap hero-in">
<div class="hero-txt"><p class="eyebrow">/ Commerciële regie voor het mkb</p>
<h1 data-split>Waar laat jij <em>omzet liggen?</em></h1>
<p class="lead">Ik breng scherp in beeld waarom commerciële resultaten achterblijven en zorg dat ze structureel verbeteren.</p>
<div class="acts">{KENNIS}<a class="ghost" href="#herken">Herken je dit? {icon('arrow-down')}</a></div></div>
<div class="hero-ui">
<div class="story" data-story aria-label="Van wirwar naar een helder pad: scan, regie, resultaat">
<div class="story-h"><span class="st live">Clearpath</span>{"".join(f'<span class="step" data-s="{k}"><b>0{k}</b>{w}<i></i></span>' for k, w in ((1, "Scan"), (2, "Regie"), (3, "Resultaat")))}</div>
<div class="stage">
<svg viewBox="0 0 460 250" aria-hidden="true">
<g class="gridl">{"".join(f'<line x1="0" x2="460" y1="{y}" y2="{y}"/>' for y in (50, 100, 150, 200))}</g>
<path class="tangle" pathLength="1" d="M20 210C70 120 120 236 150 150S110 50 196 104 270 226 300 142 240 36 330 74 430 196 440 70"/>
<path class="tangle t2" pathLength="1" d="M30 120C90 220 140 40 200 170S300 30 330 180 400 90 440 150"/>
<path class="road-base" d="M20 232C140 228 220 176 284 124S392 42 440 30"/>
<path class="road" data-road pathLength="1" d="M20 232C140 228 220 176 284 124S392 42 440 30"/>
<circle class="runner" r="5"/>
</svg>
<span class="issue" style="--x:14%;--y:30%;--d:0s">Jij bent de hoofdverkoper</span>
<span class="issue" style="--x:48%;--y:12%;--d:.35s">Geen nieuwe klanten</span>
<span class="issue" style="--x:30%;--y:66%;--d:.7s">Energie lekt weg</span>
<span class="issue" style="--x:56%;--y:58%;--d:1.05s">Rendement blijft achter</span>
{"".join(f'<span class="node" data-at="{a}" style="--d:{d}s"><b></b><span>{w}</span></span>' for a, d, w in ((.3, .5, "Focus"), (.58, 1.1, "Structuur"), (.84, 1.7, "Regie")))}
</div>
<div class="story-f">
<p class="cap"><span data-c="1">Waar lekt je omzet weg?</span><span data-c="2">Eén helder pad: focus, structuur en regie.</span><span data-c="3">Een commerciële organisatie die werkt, ook zonder jou.</span></p>
<div class="res">{"".join(f'<span style="--w:{w}%;--d:{d}s"><em>{n}</em><i></i></span>' for n, w, d in (("Rendement", 82, 0), ("Rust", 70, .15), ("Waarde", 90, .3)))}</div>
</div>
</div></div></div>
<div class="wrap stats">
<div><b><span data-count="20">20</span>+</b><p>jaar aan tafel met ondernemers en zakelijk leiders</p></div>
<div><b>CFP®</b><p>Certified Financial Planner, commercieel én financieel</p></div>
<div><b>1</b><p>helder doel per project, met een meetbaar resultaat</p></div>
</div></section>

<div class="flow">{FLOWLINE}
<section class="sec" id="herken"><div class="wrap old">
<div class="rv"><p class="eyebrow">/ Herken je dit?</p>
<h2 class="h2">Zo laten de meeste ondernemers <em>omzet liggen.</em></h2>
<p class="sub">Niet door de markt, maar door wat er binnen gebeurt.</p>
<ol class="nums">{"".join(f'<li><span>{i + 1:02d}</span><p><b>{a}</b> {b}</p></li>' for i, (a, b) in enumerate(HERKEN))}</ol></div>
<div class="oldcard rv" data-dark data-swap data-state="nu">
<div class="mono row"><span>Wie doet wat?</span><span class="seg" role="group" aria-label="Vergelijk"><button type="button" data-to="nu" aria-pressed="true">Nu</button><button type="button" data-to="straks" aria-pressed="false">Na Clearpath</button></span></div>
<p class="oldtitle"><span class="sw a">Alles op <em>jouw</em> schouders.</span><span class="sw b">Ieder zijn rol. <em>Jij</em> stuurt.</span></p>
<p class="oldsub"><span class="sw a">Jij verkoopt, zoekt klanten, stuurt het team en bewaakt marges en cijfers. Je bedrijf groeit dus nooit harder dan jij kunt werken.</span><span class="sw b">Elke taak heeft een vaste eigenaar of een vast proces. Jij houdt overzicht en neemt de keuzes die ertoe doen.</span></p>
<ol class="roles">{"".join(f'<li style="--i:{i}"><span>{w}</span><i></i><b><span class="sw a">Jij</span><span class="sw b">{o}</span></b></li>' for i, (w, o) in enumerate([("Verkoop", "Salesteam"), ("Acquisitie", "Vast proces"), ("Salesteam", "Duidelijke rollen"), ("Marges", "Prijsafspraken"), ("Cijfers", "Vast ritme")]))}</ol>
<p class="mono sum"><span>5 taken</span><span><span class="sw a">1 persoon</span><span class="sw b">Jij houdt de regie</span></span></p></div>
</div></section>

<section class="sec"><div class="wrap"><p class="statement" data-words><b>Het ligt zelden aan de markt.</b> Wanneer commerciële resultaten achterblijven, ligt de oorzaak meestal dichter bij huis. Het ontbreekt aan focus, structuur en regie. Mijn rol is niet die van extra verkoper: ik zorg dat je commerciële organisatie werkt, ook zonder mij.</p></div></section>

<section class="sec"><div class="wrap">
<div class="rv"><p class="eyebrow">/ Diensten</p><h2 class="h2">Breng het in beeld. <em>Los het structureel op.</em></h2>
<p class="sub">Drie manieren waarop ik ondernemers help, elk met een helder doel.</p></div>
<div class="rv tabwrap">{TABS}</div></div></section>
</div>
{MARQ}
<div class="flow">
<section class="sec"><div class="wrap">
<div class="rv center"><p class="eyebrow">/ Aanpak</p><h2 class="h2">Geen vaste rol. <em>Wel een helder doel.</em></h2></div>
<ol class="route">{"".join(f'<li class="rv">{icon(i)}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in STEPS)}</ol>
<p class="center rv"><a class="arrow" href="aanpak.html">Bekijk de hele aanpak {icon('arrow-right')}</a></p></div></section>

<section class="sec"><div class="wrap">
<div class="rv"><h2 class="h2">Wat groei <em>werkelijk oplevert.</em></h2></div>
<div class="bento">
<div class="tile rv"><h3>Rendement</h3><p>Groei die je terugziet in je marge, niet alleen in je omzet.</p>
{panel("Omzet en rendement", "Trend", CHART, "in-tile")}</div>
<div class="tile soft rv"><h3>Rust</h3><p>Een commerciële organisatie die werkt, ook als jij er niet bovenop zit.</p>
{panel("Jouw organisatie", "Zelfstandig", checks([("Salesproces", "Staat en wordt gevolgd"), ("Team", "Weet wat er moet gebeuren"), ("Jij", "Stuurt op hoofdlijnen")]), "in-tile")}</div>
<div class="tile dark rv" data-dark><h3>Waarde</h3><p class="quote">Wat we samen opbouwen, blijft werken als ik vertrek.</p><p>Een onderneming die minder van jou afhangt, is meer waard.</p></div>
</div></div></section>

<section class="sec"><div class="wrap peter rv">
<img class="avatar" src="img/peter.webp" alt="Peter van Ooijen" width="104" height="104" loading="lazy">
<blockquote><p>“Omzet is waar het begint, niet waar het ophoudt. Het gaat om wat groei werkelijk oplevert: in rendement, in rust en in waarde van de onderneming.”</p>
<footer><b>Peter van Ooijen CFP®</b><span>Ondernemer, commercieel en financieel</span></footer></blockquote>
<a class="arrow" href="over.html">Meer over Peter {icon('arrow-right')}</a></div></section>
</div>
{CTA}"""

SVC = [
    ("regie", "Regie", "c1", "Commerciële regie", "Focus, structuur en regie, zodat groei niet meer van jou alleen afhangt.",
     "Wanneer commerciële resultaten achterblijven, ontbreekt het meestal aan focus, structuur en regie. Ik breng scherp in beeld waar het knelt en zorg dat het structureel verbetert. Ik ben geen extra verkoper: ik zorg dat je commerciële organisatie werkt, ook zonder mij.",
     [("Jij bent niet langer de hoofdverkoper", "Het commerciële werk rust niet meer op jouw schouders."),
      ("Energie naar kansen die renderen", "Minder tijd aan kansen die uiteindelijk weinig opleveren."),
      ("Grip op je salesmensen", "De juiste mensen op de juiste plek, met een helder doel.")], UI_REGIE),
    ("klanten", "Klanten", "c2", "Nieuwe klanten vinden", "Nieuwe klanten vinden begint vóór het eerste gesprek.",
     "Bedrijven groeien, investeren, breiden uit of krijgen nieuwe behoeften. Juist daar ontstaan commerciële kansen. Met slimme tools en een eigen aanpak ontdek ik welke marktontwikkelingen kansen bieden voor jouw onderneming.",
     [("Marktontwikkelingen in beeld", "Ik ontdek welke ontwikkelingen kansen bieden voor jou."),
      ("Kansen gekwalificeerd", "Alleen de kansen die echt bij je onderneming passen."),
      ("De juiste beslissers", "Benaderd met een concrete aanleiding om in gesprek te gaan.")], UI_KLANT),
    ("financieel", "Financieel", "c3", "Commercieel en financieel", "Omzet is waar het begint, niet waar het ophoudt.",
     "Regelmatig blijkt een commercieel vraagstuk dieper te gaan: over marges en financiering, over strategische keuzes of over de toekomst van de onderneming. Ook dan blijf ik een betrokken gesprekspartner.",
     [("Marges en rendement", "Groei die je terugziet in wat het werkelijk oplevert."),
      ("Financiering", "Een gesprekspartner die de cijfers achter de commercie begrijpt."),
      ("Strategie en toekomst", "Keuzes die bijdragen aan de waarde van je onderneming.")], UI_FIN),
]


PANEL_IMG = {"regie": "overleg-tafel", "klanten": "werksessie", "financieel": "boardroom"}


def agent(s):
    key, label, col, h, lead, txt, feats, ui = s
    return f"""<section class="agent" id="{key}"><div class="wrap agent-in">
<p class="dot {col}">{label}</p>
<div><div class="rv"><h2 class="h2">{h}</h2><p class="sub">{lead}</p><p class="body">{txt}</p></div>
<div class="panel rv"><img src="img/{PANEL_IMG[key]}.webp" alt="" loading="lazy">{ui}</div>
<dl class="feats">{"".join(f'<div class="rv"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in feats)}</dl></div>
</div></section>"""


DIENSTEN = head("Diensten", "Drie bouwstenen. <em>Eén helder doel.</em>",
                "Commerciële regie, nieuwe klanten vinden en commercieel én financieel sparren. Altijd gericht op rendement, rust en waarde.") + \
    f'<div class="flow">{FLOWLINE}{"".join(agent(s) for s in SVC)}</div>' + CTA

AANPAK_STEPS = [
    ("Kennismaken", "We bespreken waar je staat, wat je herkent en waar de grootste kansen liggen. Meteen concreet."),
    ("Scherp in beeld", "Ik zoek de vraag achter de vraag. Meestal ligt de oorzaak dichter bij huis: focus, structuur en regie."),
    ("Afgebakend project", "Een duidelijk begin, een duidelijk eind en een meetbaar resultaat. Geen vaste rol, wel een helder doel."),
    ("Overdracht", "Je commerciële organisatie draait zelfstandig. Gaat de vraag dieper, over marges of financiering? Dan blijf ik betrokken."),
]

AANPAK = head("Aanpak", "Geen vaste rol. <em>Wel een helder doel.</em>", "Zo verloopt een traject, van eerste gesprek tot overdracht.") + f"""
<div class="flow">{FLOWLINE}<section class="sec"><div class="wrap">
<ol class="route big">{"".join(f'<li class="rv"><span class="mono">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(AANPAK_STEPS))}</ol></div></section>
<section class="sec"><div class="wrap"><p class="statement" data-words><b>Waarom afgebakend?</b> Een project met een begin en een eind dwingt tot focus. Je weet vooraf wat je mag verwachten en achteraf wat het heeft opgeleverd. Wat we samen opbouwen, blijft werken als ik vertrek.</p></div></section>
<section class="sec"><div class="wrap"><figure class="band rv"><img src="img/pad-heuvels.webp" alt="Weg die door een heuvellandschap slingert" loading="lazy"><figcaption>Rendement, rust en waarde van de onderneming.</figcaption></figure></div></section>
</div>{CTA}"""

OVER = head("Over Peter", "Peter van Ooijen <em>CFP®</em>", "Ondernemer, commercieel en financieel. Ruim twintig jaar aan tafel met ondernemers en zakelijk leiders.") + f"""
<div class="flow">{FLOWLINE}<section class="sec"><div class="wrap split">
<figure class="rv portrait"><img src="img/peter.webp" alt="Peter van Ooijen" loading="lazy"></figure>
<div class="rv"><h2 class="h2">De vraag <em>achter de vraag.</em></h2>
<p class="body">Ruim twintig jaar zit ik aan tafel met ondernemers en zakelijk leiders. Over hun commercie, hun cijfers en de keuzes die ertoe doen. Als ondernemer weet ik hoe het is wanneer alles op jouw schouders rust.</p>
<p class="body">Mijn kracht zit in de combinatie: commercieel scherp, financieel onderlegd en altijd op zoek naar de vraag achter de vraag.</p>
<a class="arrow" href="{LINKEDIN}" rel="noopener" target="_blank">Meer over mij op LinkedIn {icon('arrow-up-right')}</a></div></div></section>
<section class="sec"><div class="wrap"><div class="bento three">
<div class="tile dark rv" data-dark>{icon('briefcase')}<h3>Ondernemer</h3><p>Weet hoe het is wanneer alles op jouw schouders rust.</p></div>
<div class="tile rv">{icon('chart-line-up')}<h3>Commercieel</h3><p>Scherp op focus, structuur en regie in je verkoop.</p></div>
<div class="tile soft rv">{icon('calculator')}<h3>Financieel</h3><p>Certified Financial Planner, thuis in marges en financiering.</p></div></div></div></section>
<section class="sec"><div class="wrap"><p class="statement" data-words><b>Omzet is waar het begint, niet waar het ophoudt.</b> Het gaat om wat groei werkelijk oplevert: in rendement, in rust en in waarde van de onderneming.</p></div></section>
</div>{CTA}"""

EXPECT = [
    ("map-pin", "Waar je nu staat", "Je vertelt waar het knelt. Ik luister naar wat je herkent en waar je omzet laat liggen."),
    ("magnifying-glass", "De vraag achter de vraag", "We kijken of de oorzaak ligt bij focus, structuur of regie. Meestal ligt die dichter bij huis dan de markt."),
    ("path", "Een concrete eerste stap", "Je gaat weg met een helder beeld van wat een afgebakend project voor jou kan opleveren."),
]
FAQ = [
    ("Ben jij een extra verkoper?", "Nee. Mijn rol is niet die van extra verkoper. Ik zorg dat je commerciële organisatie werkt, ook zonder mij."),
    ("Hoe ziet een traject eruit?", "Ik werk in afgebakende projecten, met een duidelijk begin, een duidelijk eind en een meetbaar resultaat. Geen vaste rol, wel een helder doel."),
    ("Voor wie werk je?", "Voor ondernemers en zakelijk leiders in het mkb die merken dat hun commerciële resultaten achterblijven."),
    ("En als de vraag dieper gaat dan commercie?", "Dan blijf ik een betrokken gesprekspartner, commercieel en financieel: over marges, financiering, strategische keuzes of de toekomst van je onderneming."),
    ("Hoe lang duurt de kennismaking?", "Een half uur. Je kiest zelf een moment in de agenda hierboven, of neemt contact op via WhatsApp, telefoon of e-mail."),
]

CONTACT = f"""
<section class="hero chero" data-dark><div class="hero-bg"><img src="img/hero-pad.webp" alt="" aria-hidden="true" fetchpriority="high"></div>
<div class="wrap chero-in">
<div class="hero-txt"><p class="eyebrow">/ Kennismaken</p>
<h1 data-split>Waar laat jij omzet liggen? <em>Laten we het onderzoeken.</em></h1>
<p class="lead">Een gesprek van 30 minuten met Peter van Ooijen. We kijken samen waar je omzet laat liggen en wat de eerste stap is.</p>
<ul class="proof"><li>{icon('clock')}30 minuten, op een moment dat jou uitkomt</li><li>{icon('seal-check')}Certified Financial Planner (CFP®)</li><li>{icon('handshake')}Ruim twintig jaar aan tafel met ondernemers</li></ul>
<div class="who"><img class="avatar sm" src="img/peter.webp" alt="Peter van Ooijen" width="52" height="52"><span><b>Peter van Ooijen CFP®</b>Ondernemer, commercieel en financieel</span></div>
</div>
<div class="book" id="plannen"><div class="book-h"><span><b>Plan je kennismaking</b><small>30 minuten · online agenda</small></span><em class="st live">Agenda open</em></div>
<div class="calendly-inline-widget" data-url="{CAL}/30min?hide_gdpr_banner=1&hide_event_type_details=1&primary_color=2f7f7b" style="min-width:280px;height:640px"><div class="cal-gate"><i class="ph ph-calendar-blank" aria-hidden="true"></i><p><b>De agenda draait via Calendly.</b> Calendly plaatst cookies. Geef toestemming om de agenda hier te laden, of open hem in een nieuw tabblad.</p><button type="button" class="pill" data-consent="yes"><span>Agenda laden</span><b>{icon('arrow-down')}</b></button><a class="arrow" href="{CAL}/30min" target="_blank" rel="noopener">Open in Calendly {icon('arrow-up-right')}</a></div></div>
<noscript><a class="pill" href="{CAL}"><span>Plan een kennismaking</span></a></noscript></div>
</div></section>

<div class="flow">
<section class="sec"><div class="wrap quiz rv" data-quiz>
<div><p class="eyebrow">/ Snelle check</p><h2 class="h2">Hoeveel van deze <em>herken jij?</em></h2>
<p class="sub">Tik aan wat bij jouw onderneming past.</p></div>
<div class="opts">{"".join(f'<button type="button" class="opt" aria-pressed="false"><i class="ph ph-check"></i><span><b>{a}</b> {b}</span></button>' for a, b in HERKEN)}</div>
<div class="meter" data-dark><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"/><circle class="val" cx="60" cy="60" r="52" pathLength="100"/></svg>
<p class="score"><b data-score>0</b>/5</p>
<p class="verdict" data-verdict aria-live="polite">Tik aan wat je herkent.</p>
<a class="pill" href="#plannen"><span>Plan je kennismaking</span><b>{icon('arrow-up-right')}</b></a></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="rv"><p class="eyebrow">/ Het gesprek</p><h2 class="h2">Wat je van 30 minuten <em>mag verwachten.</em></h2></div>
<div class="expect">{"".join(f'<div class="rv"><span class="mono">{i + 1:02d}</span>{icon(ic)}<h3>{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(EXPECT))}</div>
</div></section>

<section class="sec"><div class="wrap peter rv">
<img class="avatar" src="img/peter.webp" alt="Peter van Ooijen" width="104" height="104" loading="lazy">
<blockquote><p>“Mijn rol is niet die van extra verkoper. Ik zorg dat je commerciële organisatie werkt, ook zonder mij.”</p>
<footer><b>Peter van Ooijen CFP®</b><span>Ondernemer, commercieel en financieel</span></footer></blockquote>
<a class="arrow" href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn {icon('arrow-up-right')}</a></div></section>

<section class="sec"><div class="wrap">
<div class="rv"><h2 class="h2">Liever direct <em>contact?</em></h2></div>
<div class="ways rv">
<a href="{WA}" rel="noopener" target="_blank">{icon('whatsapp-logo')}<span><b>WhatsApp</b>{TEL_TXT}</span>{icon('arrow-up-right')}</a>
<a href="tel:{TEL}">{icon('phone')}<span><b>Bel me</b>{TEL_TXT}</span>{icon('arrow-up-right')}</a>
<a href="mailto:{MAIL}">{icon('envelope-simple')}<span><b>E-mail</b>{MAIL}</span>{icon('arrow-up-right')}</a>
<a href="{LINKEDIN}" rel="noopener" target="_blank">{icon('linkedin-logo')}<span><b>LinkedIn</b>Peter van Ooijen</span>{icon('arrow-up-right')}</a>
</div></div></section>

<section class="sec"><div class="wrap faq">
<div class="rv"><p class="eyebrow">/ Vragen</p><h2 class="h2">Goed om te <em>weten.</em></h2></div>
<div class="rv">{"".join(f'<details><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q, a in FAQ)}</div>
</div></section>
</div>"""

YEAR = 2026
LEGAL = {  # slug -> (title, source body in legal/, original source)
    "algemene-voorwaarden": ("Algemene voorwaarden", "av"),
    "privacy": ("Privacyverklaring", "privacybeleid"),
    "disclaimer": ("Disclaimer", "disclaimer"),
}


def legal_page(slug):
    title, src = LEGAL[slug]
    doc = (ROOT / "legal" / f"{src}.html").read_text(encoding="utf-8").replace(MAIL, f'<a href="mailto:{MAIL}">{MAIL}</a>')
    others = "".join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{LEGAL[s][0]}</a>' for s in LEGAL)
    return head("Juridisch", title, "Clearpath Advisory, handelsnaam van P. van Ooijen.<br>KvK 61308692, Merel 46, Bodegraven.") + f"""
<section class="sec"><div class="wrap docwrap">
<aside class="doc-nav"><p class="mono">Juridisch</p>{others}<p class="doc-note">Dit document is alleen in het Nederlands beschikbaar.</p></aside>
<article class="doc notranslate" lang="nl">{doc}</article>
</div></section>"""


PAGES = {
    "index": ("Clearpath Advisory | Commerciële regie voor het mkb", "Ik breng scherp in beeld waarom commerciële resultaten achterblijven en zorg dat ze structureel verbeteren.", HOME),
    "diensten": ("Diensten | Clearpath Advisory", "Commerciële regie, nieuwe klanten vinden en commercieel en financieel sparren voor het mkb.", DIENSTEN),
    "aanpak": ("Aanpak | Clearpath Advisory", "Afgebakende projecten met een duidelijk begin, eind en meetbaar resultaat.", AANPAK),
    "over": ("Over Peter van Ooijen | Clearpath Advisory", "Ruim twintig jaar aan tafel met ondernemers: commercieel scherp en financieel onderlegd.", OVER),
    "contact": ("Kennismaken | Clearpath Advisory", "Plan een kennismaking met Peter van Ooijen of neem contact op via WhatsApp, telefoon of e-mail.", CONTACT),
    **{s: (f"{v[0]} | Clearpath Advisory", f"{v[0]} van Clearpath Advisory.", legal_page(s)) for s, v in LEGAL.items()},
}

if __name__ == "__main__":
    import hashlib
    import json
    en = json.loads((ROOT / "i18n" / "en.json").read_text(encoding="utf-8"))
    (ROOT / "js" / "en.js").write_text("window.EN=" + json.dumps(en, ensure_ascii=False, separators=(",", ":")) + ";", encoding="utf-8")
    VER = hashlib.md5((ROOT / "css/site.css").read_bytes() + (ROOT / "js/site.js").read_bytes() + (ROOT / "js/en.js").read_bytes()).hexdigest()[:8]
    ICONS = {f.stem: f.read_text(encoding="utf-8").replace('<svg ', '<svg aria-hidden="true" focusable="false" ') for f in (ROOT / "icons").glob("*.svg")}
    CSS = " ".join(l.strip() for l in ((ROOT / "css/fonts.css").read_text(encoding="utf-8") + (ROOT / "css/site.css").read_text(encoding="utf-8")).splitlines() if l.strip())
    for slug, (t, d, b) in PAGES.items():
        html = page(slug, t, d, b)
        html = re.sub(r'<i class="ph ph-([a-z-]+)"([^>]*)></i>', lambda m: f'<i class="ph ph-{m[1]}"{m[2]}>{ICONS[m[1]]}</i>', html)
        assert not re.search("[\u2014\u2013]", html), f"em/en dash in {slug}"
        for ref in re.findall(r'(?:href|src)="([^"#:?]+\.(?:html|webp|css|js|svg))', html):
            assert (ROOT / ref).exists() or ref.endswith(".html") and ref[:-5] in PAGES, f"{slug}: missing {ref}"
        (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")
    today = __import__("datetime").date.today().isoformat()
    NL = chr(10)
    urls = "".join(f"<url><loc>{BASE if s == 'index' else BASE + s + '.html'}</loc><lastmod>{today}</lastmod></url>{NL}" for s in PAGES)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>{NL}<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{NL}{urls}</urlset>{NL}', encoding="utf-8")
    (ROOT / "robots.txt").write_text(NL.join(["User-agent: *", "Allow: /", f"Sitemap: {BASE}sitemap.xml", ""]), encoding="utf-8")
    import i18n_scan
    missing = [s for s in i18n_scan.strings() if s not in en]
    assert not missing, f"untranslated (add to i18n/en.json): {missing}"
    print("built", len(PAGES), "pages, v", VER)
