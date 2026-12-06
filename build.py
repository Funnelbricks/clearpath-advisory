"""Clearpath Advisory site generator. Edit content here, run `python build.py`, commit the HTML."""
import pathlib, re

ROOT = pathlib.Path(__file__).parent
CAL = "https://calendly.com/verbeterjezaken-info"
TEL, TEL_TXT = "+31683826581", "06 83 82 65 81"
WA = "https://wa.me/31683826581"
MAIL = "info@verbeterjezaken.nl"  # ponytail: swap to the Clearpath domain once it exists
LINKEDIN = "https://www.linkedin.com/in/peter-van-ooijen/"

NAV = [("index", "Home"), ("diensten", "Diensten"), ("aanpak", "Aanpak"), ("over", "Over Peter"), ("contact", "Contact")]

MARK = """<svg class="mark" viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" fill="#2f7f7b"/>
<path d="M46 100C50 70 68 50 100 44V58C78 61 64 76 60 100Z" fill="#fff"/><path d="M0 100C14 82 30 74 46 72C40 80 37 90 36 100Z" fill="#cfe3e1"/></svg>"""

LOGO = f'<a class="logo" href="index.html" aria-label="Clearpath Advisory, naar home">{MARK}<span><b>Clearpath</b><small>Advisory</small></span></a>'


def icon(name):
    return f'<i class="ph ph-{name}" aria-hidden="true"></i>'


def page(slug, title, desc, body):
    links = "".join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in NAV)
    return f"""<!doctype html><html lang="nl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="img/mark.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
<link rel="stylesheet" href="css/site.css"><script>document.documentElement.classList.add('js')</script></head><body>
<header class="nav"><div class="wrap bar">{LOGO}<nav class="links" id="menu">{links}</nav>
<a class="btn" href="contact.html#plannen">Kennismaken</a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></div></header>
<main>{body}</main>
<footer><div class="wrap foot">
<div>{LOGO}<p>Commerciële en financiële regie voor het mkb.</p></div>
<div><h4>Pagina's</h4>{"".join(f'<a href="{s}.html">{t}</a>' for s, t in NAV)}</div>
<div><h4>Contact</h4><a href="{LINKEDIN}" rel="noopener" target="_blank">Peter van Ooijen</a><a href="tel:{TEL}">{TEL_TXT}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
</div><div class="wrap legal">&copy; Clearpath Advisory</div></footer>
<script src="js/site.js" defer></script></body></html>"""


CTA = f"""<section class="cta"><div class="wrap cta-in">
<h2>Waar laat jij omzet liggen?<span>Laten we het onderzoeken.</span></h2>
<div class="cta-acts"><a class="btn btn-lg" href="contact.html#plannen">Kennismaken</a>
<a class="chip" href="{WA}" rel="noopener" target="_blank">{icon('whatsapp-logo')} WhatsApp</a>
<a class="chip" href="tel:{TEL}">{icon('phone')} Bel me</a></div></div></section>"""

HERKEN = [
    ("user-circle", "Ben je nog altijd de belangrijkste verkoper in je eigen bedrijf?"),
    ("arrows-clockwise", "Komt je omzet vooral van bestaande klanten, terwijl nieuwe business uitblijft?"),
    ("battery-low", "Gaat er veel energie naar kansen die uiteindelijk weinig opleveren?"),
    ("users-three", "Vallen je salesmensen tegen, of vind je de juiste niet?"),
    ("chart-line-down", "Groeit je omzet, maar blijft het rendement achter?"),
]

HOME = f"""
<section class="hero"><div class="wrap hero-in">
<div class="hero-txt rv">
<p class="eyebrow">Commerciële regie voor het mkb</p>
<h1>Waar laat jij <em>omzet</em> liggen?</h1>
<p class="lead">Ik breng scherp in beeld waarom commerciële resultaten achterblijven en zorg dat ze structureel verbeteren.</p>
<div class="acts"><a class="btn btn-lg" href="contact.html#plannen">Kennismaken</a><a class="link" href="aanpak.html">Bekijk de aanpak {icon('arrow-right')}</a></div>
</div>
<figure class="hero-img rv"><img src="img/hero-pad.webp" alt="Luchtfoto van een slingerende weg door groene heuvels" width="960" height="640" fetchpriority="high"></figure>
</div></section>

<section class="sec"><div class="wrap">
<h2 class="h2 rv">Herken je dit?</h2>
<div class="herken">{"".join(f'<div class="hk rv">{icon(i)}<p>{t}</p></div>' for i, t in HERKEN)}
<a class="hk hk-cta rv" href="contact.html#plannen"><p>Eén of meer herkend? Dan is een gesprek de moeite waard.</p><span>Kennismaken {icon('arrow-right')}</span></a></div>
</div></section>

<section class="statement"><div class="wrap st-in">
<h2 class="rv">Het ligt zelden aan de markt.</h2>
<div class="rv"><p>Wanneer commerciële resultaten achterblijven, ligt de oorzaak meestal dichter bij huis. Het ontbreekt aan focus, structuur en regie, en er rust te veel op de schouders van de ondernemer.</p>
<p class="strong">Mijn rol is niet die van extra verkoper. Ik zorg dat je commerciële organisatie werkt, ook zonder mij.</p></div>
</div></section>

<section class="sec"><div class="wrap">
<h2 class="h2 rv">Waar ik je mee help</h2>
<div class="bento">
<a class="tile feat rv" href="diensten.html#regie"><img src="img/werksessie.webp" alt="Werksessie aan tafel met notitieblokken" loading="lazy"><div><h3>Commerciële regie</h3><p>Focus, structuur en sturing in je commerciële organisatie, zodat groei niet meer van jou alleen afhangt.</p></div></a>
<a class="tile rv" href="diensten.html#klanten"><div><h3>Nieuwe klanten vinden</h3><p>Marktontwikkelingen omzetten in concrete aanleidingen om met de juiste beslissers in gesprek te gaan.</p></div><span class="go">{icon('arrow-up-right')}</span></a>
<a class="tile teal rv" href="diensten.html#financieel"><div><h3>Commercieel én financieel</h3><p>Sparren over marges, financiering en strategische keuzes, wanneer de vraag dieper gaat.</p></div><span class="go">{icon('arrow-up-right')}</span></a>
</div></div></section>

<section class="sec split"><div class="wrap split-in">
<figure class="rv"><img src="img/aantekeningen.webp" alt="Hand die aantekeningen maakt naast een kop koffie" loading="lazy"></figure>
<div class="rv"><h2 class="h2">Geen vaste rol. Wel een helder doel.</h2>
<p>Ik werk in afgebakende projecten, met een duidelijk begin, een duidelijk eind en een meetbaar resultaat.</p>
<p class="quote">Wat we samen opbouwen, blijft werken als ik vertrek.</p>
<a class="link" href="aanpak.html">Zo werk ik {icon('arrow-right')}</a></div>
</div></section>

<section class="sec peter"><div class="wrap peter-in">
<div class="rv"><p class="name">Peter van Ooijen CFP®</p><p class="role">Ondernemer, commercieel en financieel</p></div>
<div class="rv"><p class="big">Ruim twintig jaar zit ik aan tafel met ondernemers en zakelijk leiders. Over hun commercie, hun cijfers en de keuzes die ertoe doen.</p>
<a class="link" href="over.html">Meer over Peter {icon('arrow-right')}</a></div>
</div></section>
{CTA}"""

DIENSTEN = f"""
<section class="pagehead"><div class="wrap"><h1 class="rv">Diensten</h1>
<p class="lead rv">Drie manieren waarop ik ondernemers help om meer uit hun commercie te halen, in rendement, in rust en in waarde van de onderneming.</p></div></section>

<section class="sec svc" id="regie"><div class="wrap svc-in">
<figure class="rv"><img src="img/overleg-tafel.webp" alt="Overleg aan tafel van bovenaf gezien" loading="lazy"></figure>
<div class="rv"><h2 class="h2">Commerciële regie</h2>
<p>Wanneer commerciële resultaten achterblijven, ontbreekt het meestal aan focus, structuur en regie. Ik breng scherp in beeld waar het knelt en zorg dat het structureel verbetert.</p>
<ul class="ticks"><li>Jij hoeft niet langer de belangrijkste verkoper te zijn</li><li>Energie naar de kansen die wél iets opleveren</li><li>Grip op je salesmensen en de juiste mensen op de juiste plek</li></ul>
<p class="note">Ik ben geen extra verkoper. Ik zorg dat je commerciële organisatie werkt, ook zonder mij.</p></div>
</div></section>

<section class="sec svc alt" id="klanten"><div class="wrap svc-in">
<div class="rv"><h2 class="h2">Nieuwe klanten vinden</h2>
<p>Nieuwe klanten vinden begint vóór het eerste gesprek. Bedrijven groeien, investeren, breiden uit of krijgen nieuwe behoeften. Juist daar ontstaan commerciële kansen.</p>
<ul class="ticks"><li>Met slimme tools en een eigen aanpak ontdek ik welke marktontwikkelingen kansen bieden</li><li>Ik kwalificeer die kansen</li><li>Ik benader de juiste beslissers met een concrete aanleiding om in gesprek te gaan</li></ul>
<p class="note">Zo zit je eerder aan tafel bij potentiële klanten, zonder zelf voortdurend de markt te hoeven afzoeken.</p></div>
<figure class="rv"><img src="img/gesprek.webp" alt="Twee mensen in gesprek aan een tafel bij het raam" loading="lazy"></figure>
</div></section>

<section class="sec svc" id="financieel"><div class="wrap svc-in">
<figure class="rv"><img src="img/boardroom.webp" alt="Lichte vergaderzaal met lange tafel" loading="lazy"></figure>
<div class="rv"><h2 class="h2">Commercieel én financieel</h2>
<p>Regelmatig blijkt een commercieel vraagstuk dieper te gaan: over marges en financiering, over strategische keuzes of over de toekomst van de onderneming.</p>
<p>Ook dan blijf ik een betrokken gesprekspartner, commercieel en financieel. Omzet is waar het begint, niet waar het ophoudt.</p></div>
</div></section>
{CTA}"""

STAPPEN = [
    ("handshake", "Kennismaken", "We bespreken waar je staat en waar je omzet laat liggen. Vrijblijvend, en meteen concreet."),
    ("magnifying-glass", "Scherp in beeld", "Ik breng in kaart waarom commerciële resultaten achterblijven. De vraag achter de vraag."),
    ("path", "Afgebakend project", "Een duidelijk begin, een duidelijk eind en een meetbaar resultaat. Geen vaste rol."),
    ("key", "Overdragen", "Wat we samen opbouwen, blijft werken als ik vertrek."),
]

AANPAK = f"""
<section class="pagehead"><div class="wrap"><h1 class="rv">Aanpak</h1>
<p class="lead rv">Geen vaste rol. Wel een helder doel. Zo verloopt een traject.</p></div></section>

<section class="sec"><div class="wrap">
<ol class="steps">{"".join(f'<li class="rv">{icon(i)}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in STAPPEN)}</ol>
</div></section>

<section class="sec wide"><div class="wrap"><figure class="rv band"><img src="img/pad-heuvels.webp" alt="Weg die door een heuvellandschap slingert" loading="lazy">
<figcaption>Rendement, rust en waarde van de onderneming.</figcaption></figure></div></section>

<section class="sec"><div class="wrap two">
<div class="rv"><h2 class="h2">Waarom afgebakend?</h2><p>Een project met een begin en een eind dwingt tot focus. Je weet vooraf wat je mag verwachten en achteraf wat het heeft opgeleverd.</p></div>
<div class="rv"><h2 class="h2">En daarna?</h2><p>Gaat het vraagstuk dieper, over marges, financiering of de toekomst van je onderneming? Dan blijf ik een betrokken gesprekspartner.</p></div>
</div></section>
{CTA}"""

OVER = f"""
<section class="pagehead"><div class="wrap"><h1 class="rv">Peter van Ooijen CFP®</h1>
<p class="lead rv">Ondernemer, commercieel en financieel.</p></div></section>

<section class="sec split"><div class="wrap split-in">
<figure class="rv"><img src="img/vergaderruimte.webp" alt="Lichte vergaderruimte met grote ramen" loading="lazy"></figure>
<div class="rv">
<p>Ruim twintig jaar zit ik aan tafel met ondernemers en zakelijk leiders. Over hun commercie, hun cijfers en de keuzes die ertoe doen. Als ondernemer weet ik hoe het is wanneer alles op jouw schouders rust.</p>
<p>Mijn kracht zit in de combinatie: commercieel scherp, financieel onderlegd en altijd op zoek naar de vraag achter de vraag.</p>
<p class="quote">Omzet is waar het begint, niet waar het ophoudt.</p>
<p>Het gaat om wat groei werkelijk oplevert: in rendement, in rust en in waarde van de onderneming.</p>
<a class="link" href="{LINKEDIN}" rel="noopener" target="_blank">Meer over mij op LinkedIn {icon('arrow-up-right')}</a></div>
</div></section>

<section class="sec"><div class="wrap trio">
<div class="rv">{icon('briefcase')}<h3>Ondernemer</h3><p>Weet hoe het is wanneer alles op jouw schouders rust.</p></div>
<div class="rv">{icon('chart-line-up')}<h3>Commercieel</h3><p>Scherp op focus, structuur en regie in je verkoop.</p></div>
<div class="rv">{icon('calculator')}<h3>Financieel</h3><p>Certified Financial Planner, thuis in marges en financiering.</p></div>
</div></section>
{CTA}"""

CONTACT = f"""
<section class="pagehead"><div class="wrap"><h1 class="rv">Kennismaken</h1>
<p class="lead rv">Waar laat jij omzet liggen? Laten we het onderzoeken. Plan direct een moment of neem contact op zoals het jou uitkomt.</p></div></section>

<section class="sec"><div class="wrap contact">
<div class="ways rv">
<a href="{WA}" rel="noopener" target="_blank">{icon('whatsapp-logo')}<span><b>WhatsApp</b>{TEL_TXT}</span></a>
<a href="tel:{TEL}">{icon('phone')}<span><b>Bel me</b>{TEL_TXT}</span></a>
<a href="mailto:{MAIL}">{icon('envelope-simple')}<span><b>E-mail</b>{MAIL}</span></a>
<a href="{LINKEDIN}" rel="noopener" target="_blank">{icon('linkedin-logo')}<span><b>LinkedIn</b>Peter van Ooijen</span></a>
</div>
<div class="cal rv" id="plannen"><div class="calendly-inline-widget" data-url="{CAL}?hide_gdpr_banner=1&primary_color=2f7f7b" style="min-width:300px;height:700px"></div>
<noscript><a class="btn" href="{CAL}">Plan een kennismaking</a></noscript></div>
</div></section>
<script src="https://assets.calendly.com/assets/external/widget.js" async></script>"""

PAGES = {
    "index": ("Clearpath Advisory | Commerciële regie voor het mkb", "Ik breng scherp in beeld waarom commerciële resultaten achterblijven en zorg dat ze structureel verbeteren.", HOME),
    "diensten": ("Diensten | Clearpath Advisory", "Commerciële regie, nieuwe klanten vinden en commercieel en financieel sparren voor het mkb.", DIENSTEN),
    "aanpak": ("Aanpak | Clearpath Advisory", "Afgebakende projecten met een duidelijk begin, eind en meetbaar resultaat.", AANPAK),
    "over": ("Over Peter van Ooijen | Clearpath Advisory", "Ruim twintig jaar aan tafel met ondernemers: commercieel scherp en financieel onderlegd.", OVER),
    "contact": ("Kennismaken | Clearpath Advisory", "Plan een kennismaking met Peter van Ooijen of neem contact op via WhatsApp, telefoon of e-mail.", CONTACT),
}

if __name__ == "__main__":
    (ROOT / "img" / "mark.svg").write_text(MARK.replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""), encoding="utf-8")
    for slug, (t, d, b) in PAGES.items():
        html = page(slug, t, d, b)
        assert not re.search("[\u2014\u2013]", html), f"em/en dash in {slug}"
        for ref in re.findall(r'(?:href|src)="([^"#:]+\.(?:html|webp|css|js|svg))', html):
            assert (ROOT / ref).exists() or ref.endswith(".html") and ref[:-5] in PAGES, f"{slug}: missing {ref}"
        (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")
    print("built", len(PAGES), "pages")
