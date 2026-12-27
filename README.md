# labellula.it

Il sito di [Labellula](https://github.com/dinobaldi/labellula), pubblicato con GitHub Pages su **https://labellula.it**.

- `index.html`: la pagina, testi in italiano
- `assets/lingue.js`: le traduzioni (English, Français, Deutsch, Español) della home
- `genera_sito.py`: ne ricava `/en/`, `/fr/`, `/de/`, `/es/`, più sitemap.xml, robots.txt e llms.txt (parti comuni in `seo_comune.py`)
- dopo ogni modifica: `python3 articoli/genera.py && python3 genera_sito.py` (serve macOS)
- `assets/stile.css`: grafica, chiara e scura
- `img/`: foto dell'archivio dimostrativo di ctrlalt.museum e schermate dell'app
