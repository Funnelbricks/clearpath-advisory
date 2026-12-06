"""One-off: turn the client's original legal pages (scratch fragments) into clean HTML bodies in legal/*.html.
Only the trading name changes (Verbeter Je Zaken / VJZ -> Clearpath Advisory / Clearpath); everything else is verbatim."""
import re, sys, pathlib
from bs4 import BeautifulSoup

SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "legal" / "bron"
OUT = pathlib.Path(__file__).parent / "legal"
MAIL = "info@verbeterjezaken.nl"
KEEP = {"h1", "h2", "h3", "h4", "p", "ul", "ol", "li", "strong", "b", "em", "a", "br"}


def clean(frag):
    s = BeautifulSoup(frag, "html.parser")
    for t in s(["script", "style", "noscript", "img", "figure", "button"]):
        t.decompose()
    for a in s.find_all("a"):  # pager + cloaked e-mail links
        if a.get_text(strip=True) in ("Vorige", "Volgende"):
            (a.find_parent("li") or a).decompose()
    for t in s.find_all(True):
        if t.name not in KEEP:
            t.unwrap()
        else:
            href = t.get("href") if t.name == "a" else None
            t.attrs = {"href": href} if href else {}
    html = str(s)
    html = re.sub(r"Dit e-mailadres wordt beveiligd tegen spambots\.\s*JavaScript dient ingeschakeld te zijn om het te bekijken\.", MAIL, html)
    html = html.replace("+++++++", MAIL)
    for a, b in (("Verbeter Je Zaken", "Clearpath Advisory"), ("Verbeter je Zaken", "Clearpath Advisory"),
                 ("Verbeter je zaken", "Clearpath Advisory"), ("VJZ", "Clearpath")):
        html = html.replace(a, b)
    html = re.sub(r"\s*[\u2013\u2014]\s*", lambda m: ": " if "Artikel" in html[max(0, m.start() - 12):m.start()] else " - ", html)
    html = re.sub(r"<(p|li|h\d)>\s*</\1>", "", html)
    html = re.sub(r"\n\s*\n+", "\n", html)
    return html.strip()


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name in ("av", "privacybeleid", "disclaimer"):
        h = clean((SRC / f"{name}.frag.html").read_text(encoding="utf-8"))
        h = re.sub(r"<h1>.*?</h1>", "", h, count=1, flags=re.S)  # page header renders the title
        (OUT / f"{name}.html").write_text(h, encoding="utf-8")
        left = [w for w in ("Verbeter", "VJZ", "\u2013", "\u2014", "+++") if w in h]
        print(name, len(h), "leftovers:", left)
