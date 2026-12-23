# Sin tarjeta gráfica

Qué entiende de tus fotos un ordenador normal

Textos y análisis by Dino Baldi · Labellula 0.4.4 · pruebas de diciembre de 2026

Cuando se habla de inteligencia artificial aplicada a las fotos, la primera pregunta es siempre la misma: ¿qué tarjeta gráfica hace falta? Para que escriba título y descripción, hace falta de verdad. Pero buena parte de lo que permite volver a encontrar una foto no necesita GPU: basta el procesador.

![El archivo de demostración en Labellula: 17 fotos, 17 fichas](archivio.jpg)

## Qué escribe el procesador

Para cada foto, Labellula crea un archivo de texto, la ficha, en la carpeta `_txt` junto a la imagen. Sin tarjeta gráfica rellena estos apartados:

- **Lugar y período**: a partir del GPS y de la fecha de la toma; si faltan, del nombre de la carpeta.
- **Ocasión**: del nombre de la carpeta.
- **Personas**: cuántas caras reconocibles hay (un pequeño modelo llamado YuNet).
- **Sujetos**: perro, flores, coche, ordenador… (SigLIP, un modelo que compara la imagen con frases).
- **Aspectos fotográficos**: orientación, resolución, nitidez, exposición.

Cada dato dice de dónde viene: «de EXIF», «de la carpeta», «probable». No escribe título, descripción, textos visibles ni palabras clave: eso lo hace un modelo más grande, en una tarjeta gráfica de casa o, si quieres, con el procesamiento remoto por créditos.

## Un ejemplo

![La ficha de un Commodore PET escrita solo por el procesador](scheda.jpg)

De este Commodore PET el ordenador no «sabe» nada de partida. La fecha viene de la cámara. Pavía viene del nombre de la carpeta, «2022-05-12 ctrlalt.museum Pavia - inaugurazione», y la ficha lo declara. El nombre del ordenador lo añade SigLIP, con un «probable»: al buscar «Commodore PET», aparece precisamente esta foto.

La moraleja es poco tecnológica: pon buenos nombres a las carpetas. Es el mejor regalo que puedes hacerle a tu archivo.

## Cuánto tarda

Lo medí en un portátil de 2019 (Intel i9-9880H, 8 núcleos), sin usar la tarjeta gráfica. Las fotos son las 17 de demostración repetidas seis veces.

| Fotos | Cuántas | Velocidad |
|---|---|---|
| originales, pequeñas | 102 | 7,1 y 7,3 fotos por segundo (dos pruebas) |
| ampliadas a 4.000 píxeles en el lado largo | 102 | 5,1 fotos por segundo |

A ese ritmo, 10.000 fotos necesitarían alrededor de media hora. Es una estimación, no una prueba: las fotos son pocas y repetidas, las grandes están ampliadas y no tomadas así, y un disco externo lento puede cambiar mucho.

## Dónde se equivoca

Miré los sujetos de las 17 fotos uno por uno.

- **Correctos**: Commodore PET, Apple IIc y las dos fotos del Famicom, todos marcados como «probable».
- **Genéricos**: el Commodore 64 es solo un «ordenador».
- **Equivocado**: un IBM 5114 se convirtió en un «IBM PC 5150, probable». Son dos máquinas de IBM distintas, y ese «probable» hay que tomárselo en serio.
- **Vacíos**: para el osciloscopio y la nebulosa no escribió ningún sujeto.

Es un control a ojo sobre pocas fotos, casi todas de ordenadores antiguos: no es un porcentaje de error. Y en las fotos de demostración no hay caras, así que el recuento de personas no se pone a prueba aquí. La ficha siempre se puede corregir a mano, y Labellula no reescribe las corregidas.

## Qué hace falta

Labellula es software libre para Windows, macOS y Linux. En los ordenadores que no pueden con el modelo grande, el procesador es la opción automática: no hace falta ningún código y las fotos se quedan en el ordenador. La primera vez descarga los modelos (unos 210 MB para los sujetos). En los Mac Intel que solo tienen Python 3.14 funciona todo menos los sujetos.

[Descargar Labellula](../../#scarica)
