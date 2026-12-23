# Il nome della cartella vale oro

Come Labellula decide dove e quando è stata scattata una foto

Testi e analisi by Dino Baldi · Labellula 0.4.4 · prove di dicembre 2026

«DCIM», «100APPLE», «Nuova cartella (3)». Oppure «2022-05-12 ctrlalt.museum Pavia - inaugurazione». La foto dentro è la stessa, ma nel secondo caso qualcuno ha già fatto metà della catalogazione. Ho provato a mettere la stessa immagine in cartelle diverse e a vedere che cosa cambia nella scheda.

![La foto della prova: un Commodore 64](c64.jpg)

## Tre testimoni

Per il luogo e la data Labellula ascolta, nell'ordine di quanto si fida:

- **Il GPS** della foto, confrontato con un elenco di località che sta sul computer.
- **La data della fotocamera**, scritta nel file (EXIF).
- **Il nome della cartella**, e in mancanza d'altro quello del file.

La scheda dice sempre chi ha parlato: «dal GPS», «da EXIF», «dalla cartella».

## La prova

La foto ha la data della fotocamera (12 maggio 2022) e nessun GPS. L'ho copiata in più cartelle e ho fatto lavorare il solo processore.

| Cartella | Luogo | Occasione |
|---|---|---|
| DCIM/100APPLE | non determinabile | Commodore (dal nome del file) |
| Canon | non determinabile | Commodore (dal nome del file) |
| Casa | non determinabile | Casa |
| 2022-05-12 ctrlalt.museum Pavia - inaugurazione | Pavia (dalla cartella) | ctrlalt.museum Pavia - inaugurazione |
| 2024-02-04 Torino - fiera | Torino (dalla cartella) | Torino - fiera |

La riga di «Canon» sembra banale e non lo è: Canon è anche un comune francese. Labellula conosce le marche più comuni e non le scambia per luoghi. L'aveva segnalato uno dei primi tester.

## Quando i testimoni litigano

Nella cartella «2024-02-04 Torino - fiera» la data del nome non torna con quella della fotocamera. Labellula tiene la data EXIF e annota in fondo alla scheda che i due sono in contrasto: forse l'orologio era sbagliato, forse la foto è stata archiviata dopo.

Poi ho aggiunto a una copia un GPS artificiale, a Pavia, e l'ho messa in «2022-05-12 gita a Torino». Ha vinto il GPS: luogo Pavia, occasione «gita a Torino». Il nome della cartella, in questo caso, racconta l'evento e non il posto.

## Dove si può sbagliare

- Senza GPS il luogo della cartella viene creduto. Se in «Torino - fiera» finisce per errore una foto scattata a Pavia, la scheda dirà Torino. Nella riga in fondo il luogo è segnato «presunto».
- La data della fotocamera vince sul nome: se l'orologio è sbagliato, è sbagliata la scheda.
- Una cartella come «Casa» diventa un'occasione, ma non dice dove.
- Sono poche prove fatte apposta, non una misura su un archivio vero.

## Cosa conviene fare

Un nome con **data, luogo e occasione** costa dieci secondi: «2026-08-14 Ginevra - vacanza». Non serve rifare l'archivio: basta cominciare dalle prossime.

[Scarica Labellula](../../#scarica)
