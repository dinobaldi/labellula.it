"""Genera le pagine degli articoli in 5 lingue da <articolo>/lingue/<L>.md, e l'indice articoli/index.html.
Entrano nell'indice solo gli articoli elencati in PUBBLICATI (le bozze non vanno nel repository)."""
import os, re, html, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from seo_comune import SITO, LINGUE, NOMI, AUTORE, SOFTWARE, percorso, url, testa, script, altre_lingue, data_git
D = os.path.dirname(os.path.abspath(__file__)); E = html.escape
PUBBLICATI = ["chi-e-in-questa-foto", "nome-della-cartella", "viaggi-in-arrivo", "senza-scheda-video"]         # dal più recente
COPERTINA = {"senza-scheda-video": "archivio.jpg", "viaggi-in-arrivo": "mappa.jpg", "nome-della-cartella": "c64.jpg", "chi-e-in-questa-foto": "albero.jpg"}
T = dict(it=("articolo", "Articoli", "Come funziona Labellula, raccontato con prove e limiti.", "leggi →"),
         en=("article", "Articles", "How Labellula works, told with tests and limits.", "read →"),
         fr=("article", "Articles", "Comment fonctionne Labellula, avec essais et limites.", "lire →"),
         de=("Artikel", "Artikel", "Wie Labellula arbeitet, mit Tests und Grenzen erzählt.", "lesen →"),
         es=("artículo", "Artículos", "Cómo funciona Labellula, contado con pruebas y límites.", "leer →"))

def riga(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

def leggi(art, L):
    B = [b.strip() for b in re.split(r"\n\s*\n", open(f"{D}/{art}/lingue/{L}.md", encoding="utf-8").read().strip())]
    tit, sotto, firma, out = B[0][2:], B[1], B[2], []
    for b in B[3:]:
        img = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", b)
        if b.startswith("## "): out.append(f"<h2>{riga(b[3:])}</h2>")
        elif img: out.append(f'<figure><img src="img/{img[2]}" alt="{E(img[1])}" loading="lazy"><figcaption>{riga(img[1])}</figcaption></figure>')
        elif b.startswith("- "): out.append("<ul>" + "".join(f"<li>{riga(x[2:])}</li>" for x in b.split("\n")) + "</ul>")
        elif b.startswith("|"):
            r = [[riga(c.strip()) for c in x.strip("|").split("|")] for x in b.split("\n")]
            out.append('<div class="scorri"><table><tr>' + "".join(f"<th>{c}</th>" for c in r[0]) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in r[2:]) + "</table></div>")
        else: out.append(f"<p>{riga(b)}</p>")
    return tit, sotto, firma, "\n".join(out)

def pagina(pag, L, lingue, titolo, sotto, immagine, corpo, nodo):
    su = "/"
    return f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titolo)} · Labellula</title>
{testa(pag, L, lingue, titolo, sotto, immagine, nodo)}
<link rel="icon" type="image/svg+xml" href="{su}img/labellula-marchio.svg"><link rel="stylesheet" href="{su}assets/stile.css">
<link rel="stylesheet" href="{su}articoli/articolo.css">
{script(pag, L, lingue)}</head><body>
<header class="barra"><div class="larg"><a class="marchio" href="{percorso("", L)}"><img src="{su}img/labellula-marchio.svg" alt="">Labellula</a>
<select id="lingua" class="lingua" aria-label="Lingua / Language"></select></div></header>
<main class="articolo">
{corpo}
{altre_lingue(pag, L, lingue)}
</main>
</body></html>
'''

def scrivi(pag, L, testo):
    f = f"{D}/../" + percorso(pag, L)[1:] + "index.html"
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(testo)

schede = {L: [] for L in LINGUE}
for art in PUBBLICATI + [a for a in sys.argv[1:] if a not in PUBBLICATI]:   # gli argomenti sono bozze
    lingue = [L for L in LINGUE if os.path.exists(f"{D}/{art}/lingue/{L}.md")]
    P = {L: leggi(art, L) for L in lingue}
    pag = f"articoli/{art}/"
    cover = COPERTINA.get(art)
    immagine = url(pag, "it") + "img/" + cover if cover else SITO + "img/anteprima-social.png"
    date = data_git(f"{pag}lingue/it.md")
    for L, (t, s, f, c) in P.items():
        c = c.replace('src="img/', f'src="/{pag}img/').replace('href="../../#scarica"', f'href="{percorso("", L)}#scarica"')
        corpo = f'<div class="occhiello">{T[L][0]}</div><h1>{riga(t)}</h1><p class="intro">{riga(s)}</p><p class="firma">{riga(f)}</p>\n{c}\n<p><a href="{percorso("articoli/", L)}">← {T[L][1]}</a></p>'
        nodo = {"@type": "Article", "@id": url(pag, L) + "#articolo", "mainEntityOfPage": url(pag, L), "headline": t,
                "description": s, "image": immagine, "inLanguage": L, "author": {"@id": AUTORE["@id"]},
                "about": {"@id": SOFTWARE["@id"]}}
        if date:
            nodo.update(datePublished=date[0], dateModified=date[1])
        scrivi(pag, L, pagina(pag, L, lingue, t, s, immagine, corpo, nodo))
        if art in PUBBLICATI:
            img = f'<img src="/{pag}img/{cover}" alt="{E(t)}">' if cover else ""
            schede[L].append(f'<a class="voce" href="{percorso(pag, L)}">{img}<div><h3>{riga(t)}</h3><p>{riga(s)}</p><span>{T[L][3]}</span></div></a>')
for L in LINGUE:
    corpo = f'<h1>{T[L][1]}</h1><p class="intro">{T[L][2]}</p><div class="elenco">{"".join(schede[L])}</div>'
    nodo = {"@type": "CollectionPage", "@id": url("articoli/", L) + "#pagina", "url": url("articoli/", L),
            "name": T[L][1], "inLanguage": L, "about": {"@id": SOFTWARE["@id"]}}
    scrivi("articoli/", L, pagina("articoli/", L, LINGUE, T[L][1], T[L][2], SITO + "img/anteprima-social.png", corpo, nodo))
print("ok", PUBBLICATI, "bozze:", sys.argv[1:])
