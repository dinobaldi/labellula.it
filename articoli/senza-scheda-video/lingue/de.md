# Ohne Grafikkarte

Was ein normaler Computer von deinen Fotos versteht

Texte und Analyse by Dino Baldi · Labellula 0.4.4 · Tests vom Dezember 2026

Wenn es um künstliche Intelligenz und Fotos geht, lautet die erste Frage immer gleich: Welche Grafikkarte braucht man? Um Titel und Beschreibung schreiben zu lassen, braucht man wirklich eine. Doch ein guter Teil dessen, was ein Foto wiederfindbar macht, kommt ohne GPU aus: Der Prozessor reicht.

![Das Demo-Archiv in Labellula: 17 Fotos, 17 Karteikarten](archivio.jpg)

## Was der Prozessor schreibt

Zu jedem Foto legt Labellula eine Textdatei an, die Karteikarte, im Ordner `_txt` neben dem Bild. Ohne Grafikkarte füllt es diese Felder aus:

- **Ort und Zeit**: aus GPS und Aufnahmedatum; fehlen sie, aus dem Ordnernamen.
- **Anlass**: aus dem Ordnernamen.
- **Personen**: wie viele erkennbare Gesichter zu sehen sind (ein kleines Modell namens YuNet).
- **Motive**: Hund, Blumen, Auto, Computer… (SigLIP, ein Modell, das das Bild mit Sätzen vergleicht).
- **Fotografische Merkmale**: Format, Auflösung, Schärfe, Belichtung.

Jede Angabe nennt ihre Herkunft: „aus EXIF“, „aus dem Ordner“, „wahrscheinlich“. Titel, Beschreibung, sichtbare Texte und Schlagwörter schreibt er nicht: Das übernimmt ein größeres Modell, auf einer Grafikkarte zu Hause oder, wenn du möchtest, über die Fernverarbeitung mit Guthaben.

## Ein Beispiel

![Die Karteikarte eines Commodore PET, allein vom Prozessor geschrieben](scheda.jpg)

Über diesen Commodore PET „weiß“ der Computer anfangs nichts. Das Datum kommt von der Kamera. Pavia kommt aus dem Ordnernamen „2022-05-12 ctrlalt.museum Pavia - inaugurazione“, und die Karte sagt das auch. Den Namen des Computers ergänzt SigLIP mit dem Zusatz „wahrscheinlich“: Die Suche nach „Commodore PET“ findet genau dieses Foto.

Die Moral ist wenig technisch: Benenne deine Ordner gut. Es ist das größte Geschenk, das du deinem Archiv machen kannst.

## Wie lange es dauert

Gemessen habe ich auf einem Laptop von 2019 (Intel i9-9880H, 8 Kerne), ohne die Grafikkarte zu nutzen. Die Fotos sind die 17 Demobilder, sechsmal wiederholt.

| Fotos | Anzahl | Geschwindigkeit |
|---|---|---|
| Originale, klein | 102 | 7,1 und 7,3 Fotos pro Sekunde (zwei Läufe) |
| auf 4.000 Pixel an der langen Seite vergrößert | 102 | 5,1 Fotos pro Sekunde |

In diesem Tempo bräuchten 10.000 Fotos etwa eine halbe Stunde. Das ist eine Schätzung, kein Test: Die Fotos sind wenige und wiederholt, die großen wurden vergrößert und nicht so aufgenommen, und eine langsame externe Festplatte kann viel ändern.

## Wo er sich irrt

Ich habe die Motive der 17 Fotos einzeln angesehen.

- **Richtig**: Commodore PET, Apple IIc und die beiden Famicom-Fotos, alle mit „wahrscheinlich“.
- **Allgemein**: Der Commodore 64 ist nur ein „Computer“.
- **Falsch**: Aus einem IBM 5114 wurde ein „IBM PC 5150, wahrscheinlich“. Das sind zwei verschiedene IBM-Rechner, und dieses „wahrscheinlich“ sollte man ernst nehmen.
- **Leer**: Beim Oszilloskop und beim Nebel steht gar kein Motiv.

Das ist eine Kontrolle mit bloßem Auge an wenigen Fotos, fast alle von historischen Computern: keine Fehlerquote. Und auf den Demofotos gibt es keine Gesichter, das Zählen der Personen wird hier also nicht geprüft. Eine Karte lässt sich immer von Hand korrigieren, und korrigierte Karten überschreibt Labellula nicht.

## Was man braucht

Labellula ist freie Software für Windows, macOS und Linux. Auf Computern, die das große Modell nicht schaffen, ist der Prozessor die automatische Wahl: Es braucht keinen Code, und die Fotos bleiben auf dem Computer. Beim ersten Mal werden die Modelle geladen (etwa 210 MB für die Motive). Auf Intel-Macs, die nur Python 3.14 haben, funktioniert alles außer den Motiven.

[Labellula herunterladen](../../#scarica)
