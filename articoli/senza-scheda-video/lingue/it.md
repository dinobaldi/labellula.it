# Senza scheda video

Cosa capisce delle tue foto un computer normale

Testi e analisi by Dino Baldi · Labellula 0.4.4 · prove di dicembre 2026

Quando si parla di intelligenza artificiale sulle foto, la prima domanda è sempre la stessa: che scheda video serve? Per farsi scrivere titolo e descrizione, serve davvero. Ma una buona parte di ciò che permette di ritrovare una foto non ha bisogno di una GPU: basta il processore.

![L'archivio dimostrativo in Labellula: 17 foto, 17 schede](archivio.jpg)

## Cosa scrive il processore

Per ogni foto Labellula crea un file di testo, la scheda, nella cartella `_txt` accanto all'immagine. Senza scheda video compila queste voci:

- **Luogo e periodo**: dal GPS e dalla data dello scatto; se mancano, dal nome della cartella.
- **Occasione**: dal nome della cartella.
- **Persone**: quanti volti riconoscibili ci sono (un piccolo modello che si chiama YuNet).
- **Soggetti**: cane, fiori, auto, computer… (SigLIP, un modello che confronta l'immagine con delle frasi).
- **Aspetti fotografici**: orientamento, risoluzione, nitidezza, esposizione.

Ogni informazione dice da dove arriva: «da EXIF», «dalla cartella», «probabile». Non scrive titolo, descrizione, testi visibili né parole chiave: quelli li fa un modello più grande, sulla scheda video di casa oppure, se vuoi, con l'elaborazione remota a crediti.

## Un esempio

![La scheda di un Commodore PET scritta dal solo processore](scheda.jpg)

Di questo Commodore PET il computer non «sa» niente in partenza. La data viene dalla fotocamera. Pavia viene dal nome della cartella, «2022-05-12 ctrlalt.museum Pavia - inaugurazione», e la scheda lo dichiara. Il nome del computer lo aggiunge SigLIP, con un «probabile»: nella ricerca, scrivendo «Commodore PET», esce proprio questa foto.

La morale è poco tecnologica: chiama bene le cartelle. È il regalo più grande che puoi fare al tuo archivio.

## Quanto ci mette

Ho misurato su un portatile del 2019 (Intel i9-9880H, 8 core), senza usare la scheda video. Le foto sono le 17 dimostrative ripetute sei volte.

| Foto | Quante | Velocità |
|---|---|---|
| originali, piccole | 102 | 7,1 e 7,3 foto al secondo (due prove) |
| ingrandite a 4.000 pixel sul lato lungo | 102 | 5,1 foto al secondo |

A quel ritmo 10.000 foto richiederebbero circa mezz'ora. È una stima, non una prova: le foto sono poche e ripetute, quelle grandi sono ingrandite e non scattate così, e un disco esterno lento può cambiare molto.

## Dove sbaglia

Sulle 17 foto ho guardato i soggetti uno per uno.

- **Giusti**: Commodore PET, Apple IIc e le due foto del Famicom, tutti segnati «probabile».
- **Generici**: il Commodore 64 è solo un «computer».
- **Sbagliato**: un IBM 5114 è diventato un «IBM PC 5150, probabile». Sono due macchine IBM diverse, e quel «probabile» va preso sul serio.
- **Vuoti**: per l'oscilloscopio e per la nebulosa non ha scritto nessun soggetto.

È un controllo a occhio su poche foto, quasi tutte di computer d'epoca: non è una percentuale di errore. E nelle foto dimostrative non ci sono volti, quindi il conteggio delle persone qui non è messo alla prova. La scheda si può sempre correggere a mano, e Labellula non riscrive quelle corrette.

## Cosa serve

Labellula è software libero per Windows, macOS e Linux. Sui computer non adatti al modello grande il processore è la scelta automatica: non serve nessun codice e le foto restano sul computer. La prima volta scarica i modelli (circa 210 MB per i soggetti). Sui Mac Intel che hanno solo Python 3.14 funziona tutto tranne i soggetti.

[Scarica Labellula](../../#scarica)
