#!/usr/bin/env python3
"""Home in 5 lingue + sitemap.xml, robots.txt, llms.txt.   python3 genera_sito.py  (dopo articoli/genera.py)
index.html è il sorgente italiano (testata riscritta tra i segni <!--seo-->); le altre lingue stanno in
assets/lingue.js e diventano /en/, /fr/, /de/, /es/. Serve macOS (osascript) per leggere lingue.js."""
import glob, html, json, os, re, subprocess
from html.parser import HTMLParser
from seo_comune import *

os.chdir(D)
js = open("assets/lingue.js", encoding="utf-8").read()
js = js[:js.index("\n(function () {")]
TESTI = json.loads(subprocess.run(["osascript", "-l", "JavaScript", "-"], input=js + "\nJSON.stringify(TESTI)",
                                  capture_output=True, text=True, check=True).stdout)


def solo_testo(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


def taglia(s, n=170):
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def traduci(h, d):
    """sostituisce il contenuto degli elementi con data-t e l'alt di quelli con data-t-alt"""
    righe = [0]
    for r in h.splitlines(True):
        righe.append(righe[-1] + len(r))
    pezzi, pila = [], []

    class P(HTMLParser):
        def pos(s):
            r, c = s.getpos()
            return righe[r - 1] + c

        def handle_starttag(s, tag, attrs):
            a = dict(attrs)
            if a.get("data-t-alt") in d:
                t = s.get_starttag_text()
                nuovo = re.sub(r'(?<![-\w])alt="[^"]*"', lambda _: f'alt="{E(d[a["data-t-alt"]])}"', t)
                pezzi.append((s.pos(), s.pos() + len(t), nuovo))
            if tag not in ("img", "br", "meta", "link", "input", "source"):
                pila.append((tag, a.get("data-t"), s.pos() + len(s.get_starttag_text())))

        def handle_endtag(s, tag):
            while pila:
                t, chiave, inizio = pila.pop()
                if t == tag:
                    if chiave in d:
                        pezzi.append((inizio, s.pos(), d[chiave]))
                    return
    P(convert_charrefs=False).feed(h)
    for a, b, nuovo in sorted(pezzi, reverse=True):
        h = h[:a] + nuovo + h[b:]
    return h


sorgente = open("index.html", encoding="utf-8").read()
# prima passata: via la vecchia testata SEO e gli script aggiunti
base = re.sub(r"\n?<!--seo-->.*?<!--/seo-->", "", sorgente, flags=re.S)
base = re.sub(r'<meta (?:name="description"|property="og:[^"]*"|name="twitter:card")[^>]*>\n?', "", base)
titolo_it = html.unescape(re.search(r"<title>(.*?)</title>", base).group(1))
m = re.search(r'name="description" content="([^"]*)"', sorgente)
desc_it = html.unescape(m.group(1))
m = re.search(r'property="og:description" content="([^"]*)"', sorgente)
social_it = html.unescape(m.group(1))


def pagina(l):
    d = {} if l == "it" else TESTI[l]
    h = base if l == "it" else traduci(base, d)
    titolo = titolo_it if l == "it" else d["titolo-pagina"]
    desc = desc_it if l == "it" else taglia(solo_testo(d["eroe-intro"]))
    nodo = {"@type": "WebPage", "@id": url("", l) + "#pagina", "url": url("", l), "name": titolo,
            "description": desc, "inLanguage": l, "about": {"@id": SOFTWARE["@id"]}}
    testata = testa("", l, LINGUE, titolo, desc, SITO + "img/anteprima-social.png", nodo)
    if l != "it":
        h = h.replace('<html lang="it">', f'<html lang="{l}">', 1)
        h = re.sub(r"<title>.*?</title>", lambda _: f"<title>{E(titolo)}</title>", h, count=1)
        h = re.sub(r'(?<![-\w])(src|href)="(assets|img)/', r'\1="/\2/', h)
        h = h.replace('href="articoli/"', f'href="/articoli/{l}/"')
    h = h.replace("</head>", f"<!--seo-->\n{testata}\n{script('', l, LINGUE)}\n<!--/seo--></head>", 1)
    h = h.replace("</footer>", f"<!--seo-->{altre_lingue('', l, LINGUE)}<!--/seo--></footer>", 1)
    return h


for l in LINGUE:
    f = "index.html" if l == "it" else f"{l}/index.html"
    os.makedirs(os.path.dirname(f) or ".", exist_ok=True)
    open(f, "w", encoding="utf-8").write(pagina(l))

# ── sitemap, robots, llms ──
voci = []
for f in sorted(glob.glob("**/index.html", recursive=True)):
    h = open(f, encoding="utf-8").read()
    u = re.search(r'<link rel="canonical" href="([^"]+)"', h).group(1)
    l = re.search(r'<html lang="(\w\w)"', h).group(1)
    alt = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', h)
    t = html.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
    ds = html.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))
    dt = data_git(f)
    voci.append((f, l, u, t, ds, alt, dt[1] if dt else None))
x = ['<?xml version="1.0" encoding="UTF-8"?>',
     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for f, l, u, t, ds, alt, dt in voci:
    x.append(f"<url><loc>{u}</loc>" + (f"<lastmod>{dt}</lastmod>" if dt else "") +
             "".join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{b}"/>' for a, b in alt) + "</url>")
open("sitemap.xml", "w").write("\n".join(x + ["</urlset>"]) + "\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITO}sitemap.xml\n")
r = ["# Labellula", "",
     "> " + desc_it + " Gira in locale con Ollama su Windows, macOS e Linux; licenza AGPL-3.0; interfaccia in italiano, "
     "inglese, francese, tedesco e spagnolo.", "",
     "> " + taglia(solo_testo(TESTI["en"]["eroe-intro"]), 400), "",
     "Autore / Author: Dino Baldi (Pavia, Italy).",
     "- [Codice sorgente e guida / Source code and guide](https://github.com/dinobaldi/labellula)",
     "- [Ultima versione / Latest release](https://github.com/dinobaldi/labellula/releases/latest)"]
for l, t in (("it", "Pagine in italiano"), ("en", "Pages in English")):
    r += ["", f"## {t}", ""] + [f"- [{v[3]}]({v[2]}): {v[4]}" for v in voci if v[1] == l]
r += ["", "## Altre lingue / Other languages", ""] + [f"- [{NOMI[l]}]({url('', l)})" for l in ("fr", "de", "es")]
open("llms.txt", "w", encoding="utf-8").write("\n".join(r) + "\n")
print("ok:", len(voci), "indirizzi")
