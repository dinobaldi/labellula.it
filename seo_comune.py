"""Parti comuni di SEO/GEO per labellula.it, usate da genera_sito.py e articoli/genera.py.
Un indirizzo per lingua (/ italiano, /en/ ...). Arrivando da fuori sulla pagina italiana si passa alla lingua
del browser (o a quella scelta), esclusi i motori di ricerca; negli altri casi solo un avviso discreto."""
import html, json, os, subprocess

D = os.path.dirname(os.path.abspath(__file__))
SITO = "https://labellula.it/"
LINGUE = ["it", "en", "fr", "de", "es"]
NOMI = dict(it="Italiano", en="English", fr="Français", de="Deutsch", es="Español")
LOCALE = dict(it="it_IT", en="en_GB", fr="fr_FR", de="de_DE", es="es_ES")
AVVISO = dict(it="Questa pagina è anche in italiano", en="This page is also available in English",
              fr="Cette page existe aussi en français", de="Diese Seite gibt es auch auf Deutsch",
              es="Esta página también está en español")
AUTORE = {"@type": "Person", "@id": SITO + "#dino", "name": "Dino Baldi", "url": "https://github.com/dinobaldi"}
SOFTWARE = {"@type": "SoftwareApplication", "@id": SITO + "#labellula", "name": "Labellula", "url": SITO,
            "applicationCategory": "MultimediaApplication", "operatingSystem": "Windows, macOS, Linux",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "license": "https://www.gnu.org/licenses/agpl-3.0.html",
            "downloadUrl": "https://github.com/dinobaldi/labellula/releases/latest",
            "sameAs": ["https://github.com/dinobaldi/labellula"], "image": SITO + "img/anteprima-social.png",
            "author": {"@id": AUTORE["@id"]}, "inLanguage": LINGUE}
E = lambda s: html.escape(s, quote=True)


def percorso(pag, l):
    """pag: '' o 'articoli/nome/'. La lingua sta subito dopo la sezione: /en/, /articoli/nome/en/"""
    return "/" + pag + ("" if l == "it" else l + "/")


def url(pag, l):
    return SITO.rstrip("/") + percorso(pag, l)


def data_git(rel):
    d = subprocess.run(["git", "-C", D, "log", "--format=%as", "--", rel], capture_output=True, text=True).stdout.split()
    return (d[-1], d[0]) if d else None


def testa(pag, l, lingue, titolo, descrizione, immagine, nodo):
    r = [f'<meta name="description" content="{E(descrizione)}">', f'<link rel="canonical" href="{url(pag, l)}">']
    r += [f'<link rel="alternate" hreflang="{x}" href="{url(pag, x)}">' for x in lingue]
    r += [f'<link rel="alternate" hreflang="x-default" href="{url(pag, "en" if "en" in lingue else "it")}">',
          f'<meta property="og:type" content="{"article" if nodo["@type"] == "Article" else "website"}">',
          '<meta property="og:site_name" content="Labellula">',
          f'<meta property="og:title" content="{E(titolo)}">', f'<meta property="og:description" content="{E(descrizione)}">',
          f'<meta property="og:image" content="{immagine}">', f'<meta property="og:url" content="{url(pag, l)}">',
          f'<meta property="og:locale" content="{LOCALE[l]}">', '<meta name="twitter:card" content="summary_large_image">']
    grafo = [AUTORE, SOFTWARE, nodo]
    j = json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False).replace("</", "<\\/")
    r.append(f'<script type="application/ld+json">{j}</script>')
    return "\n".join(r)


def script(pag, l, lingue):
    """nell'italiano inoltra i vecchi #en e ?lang=en; ovunque: selettore e avviso discreto"""
    j = lambda o: json.dumps(o, ensure_ascii=False)
    inoltro = ""
    if l == "it":
        inoltro = ("var q=new URLSearchParams(location.search).get('lang'),m=location.hash.match(/^#(en|fr|de|es)$/);"
                   "var x=q||(m&&m[1]);if(x&&x!=='it'&&LS.indexOf(x)>=0){location.replace(u(x));return}")
    return (f"<script>(function(){{var L='{l}',LS={j(lingue)},A={j(AVVISO)},B='/{pag}';"
            "function u(x){return B+(x==='it'?'':x+'/')}" + inoltro +
            "var k='labellula.lingua',p;try{p=localStorage.getItem(k)}catch(e){}p=p||(navigator.language||'').slice(0,2);"
            "function salva(x){try{localStorage.setItem(k,x)}catch(e){}}"
            + ("if(p!==L&&LS.indexOf(p)>=0&&location.hash!=='#it'&&document.referrer.indexOf(location.origin+'/')!==0"
               "&&!/bot|crawl|spider|slurp|google|bing|gpt|perplexity|lighthouse|facebookexternal|preview/i.test(navigator.userAgent)){location.replace(u(p)+location.search+location.hash);return}"
               if l == "it" else "") +
            "document.addEventListener('click',function(e){var h=e.target.closest&&e.target.closest('a[hreflang]');"
            "if(h)salva(h.hreflang)});"
            "addEventListener('DOMContentLoaded',function(){var s=document.getElementById('lingua');"
            "if(!s.options.length)LS.forEach(function(x){s.add(new Option(" + j(NOMI) + "[x],x))});"
            "s.value=L;s.onchange=function(){salva(s.value);location.href=u(s.value)};"
            "if(p===L||LS.indexOf(p)<0)return;var d=document.createElement('p');d.lang=p;d.className='avviso-lingua';"
            "var a=document.createElement('a');a.href=u(p);a.textContent=A[p]+' →';a.onclick=function(){salva(p)};"
            "var c=document.createElement('button');c.textContent='×';c.setAttribute('aria-label','Chiudi / Close');"
            "c.onclick=function(){d.remove()};d.appendChild(a);d.appendChild(c);document.body.appendChild(d)})})();</script>")


def altre_lingue(pag, l, lingue):
    return '<p class="altre-lingue">🌐 ' + " · ".join(
        f'<a href="{percorso(pag, x)}" hreflang="{x}" lang="{x}">{NOMI[x]}</a>' for x in lingue if x != l) + "</p>"
