# Der Ordnername ist Gold wert

Wie Labellula entscheidet, wo und wann ein Foto entstanden ist

Texte und Analyse by Dino Baldi · Labellula 0.4.4 · Tests vom Dezember 2026

„DCIM“, „100APPLE“, „Neuer Ordner (3)“. Oder „2022-05-12 ctrlalt.museum Pavia - inaugurazione“. Das Foto darin ist dasselbe, doch im zweiten Fall hat jemand schon die halbe Katalogisierung erledigt. Ich habe dasselbe Bild in verschiedene Ordner gelegt und nachgesehen, was sich auf der Karteikarte ändert.

![Das Testfoto: ein Commodore 64](c64.jpg)

## Drei Zeugen

Für Ort und Datum hört Labellula auf diese, in der Reihenfolge seines Vertrauens:

- **Das GPS** des Fotos, verglichen mit einem Ortsverzeichnis, das auf dem Computer liegt.
- **Das Kameradatum**, in der Datei gespeichert (EXIF).
- **Den Ordnernamen**, und wenn es sonst nichts gibt, den Dateinamen.

Die Karte sagt immer, wer gesprochen hat: „aus dem GPS“, „aus EXIF“, „aus dem Ordner“.

## Der Test

Das Foto hat das Kameradatum (12. Mai 2022) und kein GPS. Ich habe es in mehrere Ordner kopiert und allein den Prozessor arbeiten lassen.

| Ordner | Ort | Anlass |
|---|---|---|
| DCIM/100APPLE | nicht bestimmbar | Commodore (aus dem Dateinamen) |
| Canon | nicht bestimmbar | Commodore (aus dem Dateinamen) |
| Casa | nicht bestimmbar | Casa |
| 2022-05-12 ctrlalt.museum Pavia - inaugurazione | Pavia (aus dem Ordner) | ctrlalt.museum Pavia - inaugurazione |
| 2024-02-04 Torino - fiera | Turin (aus dem Ordner) | Torino - fiera |

Die Zeile „Canon“ wirkt banal und ist es nicht: Canon ist auch eine französische Gemeinde. Labellula kennt die gängigsten Marken und hält sie nicht für Orte. Gemeldet hatte das einer der ersten Tester.

## Wenn sich die Zeugen widersprechen

Im Ordner „2024-02-04 Torino - fiera“ („fiera“ heißt Messe) passt das Datum im Namen nicht zu dem der Kamera. Labellula behält das EXIF-Datum und vermerkt unten auf der Karte, dass sich beide widersprechen: Vielleicht ging die Uhr falsch, vielleicht wurde das Foto später einsortiert.

Dann habe ich einer Kopie ein künstliches GPS in Pavia gegeben und sie in „2022-05-12 gita a Torino“ (Ausflug nach Turin) gelegt. Das GPS hat gewonnen: Ort Pavia, Anlass „gita a Torino“. Hier erzählt der Ordnername das Ereignis, nicht den Ort.

## Wo man sich irren kann

- Ohne GPS wird dem Ort im Ordnernamen geglaubt. Landet ein in Pavia aufgenommenes Foto versehentlich in „Torino - fiera“, steht auf der Karte Turin. In der letzten Zeile ist der Ort als „vermutet“ markiert.
- Das Kameradatum schlägt den Namen: Geht die Uhr falsch, ist die Karte falsch.
- Ein Ordner wie „Casa“ (Zuhause) wird zum Anlass, sagt aber nicht, wo.
- Es sind wenige eigens gebaute Tests, keine Messung an einem echten Archiv.

## Was sich lohnt

Ein Name mit **Datum, Ort und Anlass** kostet zehn Sekunden: „2026-08-14 Genf - Urlaub“. Das Archiv muss man nicht neu machen: Es genügt, bei den nächsten anzufangen.

[Labellula herunterladen](../../#scarica)
