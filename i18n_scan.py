"""Collect every visible Dutch string from the built pages (text nodes + alt/aria-label/title), for i18n/en.json."""
import json, pathlib, re
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).parent
SKIP = {"script", "style", "svg", "noscript", "notranslate"}
ATTRS = ("alt", "aria-label", "title", "placeholder")


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\u00ad", "")).strip()


def keep(s):
    return bool(re.search(r"[A-Za-zÀ-ÿ]", s)) and not re.fullmatch(r"[\w.+-]+@[\w.-]+|https?://\S+|PvO|Clearpath( Advisory)?|Funnelbricks|LinkedIn|WhatsApp|CFP®", s)


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.out = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in ("br", "img", "meta", "link", "input", "path", "line", "circle", "rect"):
            self.stack.append("notranslate" if "notranslate" in (dict(attrs).get("class") or "") else tag)
        if "notranslate" in self.stack or "notranslate" in (dict(attrs).get("class") or ""):
            return
        for k, v in attrs:
            if k in ATTRS and v and keep(norm(v)):
                self.out.append(norm(v))

    def handle_endtag(self, tag):
        while self.stack and self.stack.pop() not in (tag, "notranslate"):
            pass

    def handle_data(self, d):
        if not SKIP & set(self.stack) and keep(norm(d)):
            self.out.append(norm(d))


def strings():
    seen = []
    for f in sorted(ROOT.glob("*.html")):
        p = P()
        html = f.read_text(encoding="utf-8")
        html = re.sub(r"<article class=\"doc notranslate\".*?</article>", "", html, flags=re.S)  # legal docs stay Dutch
        head = re.search(r"<title>(.*?)</title>.*?name=\"description\" content=\"(.*?)\"", html, re.S)
        p.out += [norm(head[1]), norm(head[2])]
        p.feed(html)
        seen += [s for s in p.out if s not in seen]
    js = (ROOT / "js" / "site.js").read_text(encoding="utf-8")
    seen += [s for s in re.findall(r"'([^'\n]*[a-z]{3}[^'\n]*\.)'", js) if s not in seen]
    seen += [s for s in ("Pauzeren", "Afspelen") if s not in seen]
    return seen


if __name__ == "__main__":
    d = ROOT / "i18n" / "en.json"
    have = json.loads(d.read_text(encoding="utf-8")) if d.exists() else {}
    missing = [s for s in strings() if s not in have]
    print(len(missing), "missing")
    print(json.dumps(missing, ensure_ascii=False, indent=0))
