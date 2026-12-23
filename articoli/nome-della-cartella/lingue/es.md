# El nombre de la carpeta vale oro

Cómo decide Labellula dónde y cuándo se hizo una foto

Textos y análisis by Dino Baldi · Labellula 0.4.4 · pruebas de diciembre de 2026

«DCIM», «100APPLE», «Carpeta nueva (3)». O bien «2022-05-12 ctrlalt.museum Pavia - inaugurazione». La foto de dentro es la misma, pero en el segundo caso alguien ya ha hecho la mitad de la catalogación. He puesto la misma imagen en carpetas distintas para ver qué cambia en su ficha.

![La foto de la prueba: un Commodore 64](c64.jpg)

## Tres testigos

Para el lugar y la fecha, Labellula escucha, en orden de cuánto se fía:

- **El GPS** de la foto, comparado con una lista de localidades que está en el ordenador.
- **La fecha de la cámara**, escrita en el archivo (EXIF).
- **El nombre de la carpeta**, y si no hay otra cosa, el del archivo.

La ficha dice siempre quién ha hablado: «del GPS», «de EXIF», «de la carpeta».

## La prueba

La foto tiene la fecha de la cámara (12 de mayo de 2022) y ningún GPS. La copié en varias carpetas y dejé trabajar solo al procesador.

| Carpeta | Lugar | Ocasión |
|---|---|---|
| DCIM/100APPLE | no determinable | Commodore (del nombre del archivo) |
| Canon | no determinable | Commodore (del nombre del archivo) |
| Casa | no determinable | Casa |
| 2022-05-12 ctrlalt.museum Pavia - inaugurazione | Pavía (de la carpeta) | ctrlalt.museum Pavia - inaugurazione |
| 2024-02-04 Torino - fiera | Turín (de la carpeta) | Torino - fiera |

La fila de «Canon» parece trivial y no lo es: Canon es también un municipio francés. Labellula conoce las marcas más comunes y no las confunde con lugares. Lo señaló uno de los primeros probadores.

## Cuando los testigos discrepan

En la carpeta «2024-02-04 Torino - fiera» («fiera» significa feria) la fecha del nombre no coincide con la de la cámara. Labellula conserva la fecha EXIF y anota al final de la ficha que ambas discrepan: quizá el reloj estaba mal, quizá la foto se archivó más tarde.

Después añadí a una copia un GPS artificial, en Pavía, y la puse en «2022-05-12 gita a Torino» (excursión a Turín). Ganó el GPS: lugar Pavía, ocasión «gita a Torino». Aquí el nombre de la carpeta cuenta el acontecimiento y no el sitio.

## Dónde puede haber errores

- Sin GPS se cree el lugar de la carpeta. Si una foto hecha en Pavía acaba por error en «Torino - fiera», la ficha dirá Turín. En la última línea el lugar figura como «presunto».
- La fecha de la cámara gana al nombre: si el reloj está mal, la ficha está mal.
- Una carpeta como «Casa» se convierte en una ocasión, pero no dice dónde.
- Son pocas pruebas hechas a propósito, no una medición sobre un archivo real.

## Qué conviene hacer

Un nombre con **fecha, lugar y ocasión** cuesta diez segundos: «2026-08-14 Ginebra - vacaciones». No hace falta rehacer el archivo: basta empezar por las próximas.

[Descargar Labellula](../../#scarica)
