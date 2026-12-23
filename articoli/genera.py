"""Genera le pagine degli articoli in 5 lingue da <articolo>/lingue/<L>.md, e l'indice articoli/index.html.
Entrano nell'indice solo gli articoli elencati in PUBBLICATI (le bozze non vanno nel repository)."""
import os, re, html, json, sys
D = os.path.dirname(os.path.abspath(__file__)); LINGUE = ["it", "en", "fr", "de", "es"]; E = html.escape
NOMI = dict(it="Italiano", en="English", fr="Français", de="Deutsch", es="Español")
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

def pagina(base, titolo_it, sotto_it, immagine, url, blocchi):
    """blocchi: {lingua: (titolo, html)}"""
    scelte = "".join(f'<option value="{L}">{NOMI[L]}</option>' for L in blocchi)
    corpi = "\n".join(f'<main class="articolo" lang="{L}" data-l="{L}" data-title="{E(t)} · Labellula">\n{h}\n</main>' for L, (t, h) in blocchi.items())
    return f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titolo_it)} · Labellula</title><meta name="description" content="{E(sotto_it)}">
<meta property="og:title" content="{E(titolo_it)}"><meta property="og:description" content="{E(sotto_it)}">
<meta property="og:image" content="{immagine}"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{base}img/labellula-marchio.svg"><link rel="stylesheet" href="{base}assets/stile.css">
<link rel="stylesheet" href="{base}articoli/articolo.css"></head><body>
<header class="barra"><div class="larg"><a class="marchio" href="{base}"><img src="{base}img/labellula-marchio.svg" alt="">Labellula</a>
<select id="lingua" class="lingua" aria-label="Lingua / Language">{scelte}</select></div></header>
{corpi}
<script>
const LS={json.dumps(list(blocchi))},sel=document.getElementById('lingua');
function lingua(l){{if(!LS.includes(l))l=LS.includes('en')?'en':LS[0];sel.value=l;document.documentElement.lang=l;
 document.querySelectorAll('main[data-l]').forEach(m=>{{m.hidden=m.dataset.l!==l;if(!m.hidden)document.title=m.dataset.title}})}}
function daHash(){{let l=location.hash.slice(1,3);if(!LS.includes(l)){{try{{l=localStorage.getItem('labellula.lingua')}}catch(e){{}}l=l||(navigator.language||'it').slice(0,2)}}lingua(l)}}
sel.onchange=()=>{{try{{localStorage.setItem('labellula.lingua',sel.value)}}catch(e){{}}history.replaceState(null,'','#'+sel.value);lingua(sel.value)}};
addEventListener('hashchange',daHash);daHash();
</script></body></html>
'''

SITO = "https://labellula.it/"
schede = {L: [] for L in LINGUE}
for art in PUBBLICATI + [a for a in sys.argv[1:] if a not in PUBBLICATI]:   # gli argomenti sono bozze
    lingue = [L for L in LINGUE if os.path.exists(f"{D}/{art}/lingue/{L}.md")]
    P = {L: leggi(art, L) for L in lingue}
    url = f"{SITO}articoli/{art}/"
    blocchi = {L: (t, f'<div class="occhiello">{T[L][0]}</div><h1>{riga(t)}</h1><p class="intro">{riga(s)}</p><p class="firma">{riga(f)}</p>\n{c}\n<p><a href="../#{L}">← {T[L][1]}</a></p>')
               for L, (t, s, f, c) in P.items()}
    cover = COPERTINA.get(art)
    immagine = url + "img/" + cover if cover else SITO + "img/anteprima-social.png"
    open(f"{D}/{art}/index.html", "w", encoding="utf-8").write(pagina("../../", P["it"][0], P["it"][1], immagine, url, blocchi))
    if art in PUBBLICATI:
        for L, (t, s, f, c) in P.items():
            img = f'<img src="{art}/img/{cover}" alt="">' if cover else ""
            schede[L].append(f'<a class="voce" href="{art}/#{L}">{img}<div><h3>{riga(t)}</h3><p>{riga(s)}</p><span>{T[L][3]}</span></div></a>')
blocchi = {L: (T[L][1], f'<h1>{T[L][1]}</h1><p class="intro">{T[L][2]}</p><div class="elenco">{"".join(schede[L])}</div>') for L in LINGUE}
open(f"{D}/index.html", "w", encoding="utf-8").write(pagina("../", T["it"][1], T["it"][2], SITO + "img/anteprima-social.png", SITO + "articoli/", blocchi))
print("ok", PUBBLICATI, "bozze:", sys.argv[1:])
