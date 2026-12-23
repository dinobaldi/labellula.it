# No graphics card

What an ordinary computer understands about your photos

Text and analysis by Dino Baldi · Labellula 0.4.4 · tests from December 2026

When people talk about artificial intelligence and photos, the first question is always the same: which graphics card do I need? To get a written title and description, you really do need one. But a good part of what helps you find a photo again needs no GPU: the processor is enough.

![The demo archive in Labellula: 17 photos, 17 records](archivio.jpg)

## What the processor writes

For every photo Labellula creates a text file, the record, in a `_txt` folder next to the image. Without a graphics card it fills in these fields:

- **Place and period**: from the GPS and the date the photo was taken; if they are missing, from the folder name.
- **Occasion**: from the folder name.
- **People**: how many recognisable faces there are (a small model called YuNet).
- **Subjects**: dog, flowers, car, computer… (SigLIP, a model that compares the image with a set of sentences).
- **Photographic aspects**: orientation, resolution, sharpness, exposure.

Every piece of information says where it comes from: “from EXIF”, “from the folder”, “probable”. It does not write a title, a description, visible text or keywords: those are written by a larger model, on a graphics card at home or, if you wish, through the pay-per-credit remote processing.

## An example

![The record of a Commodore PET written by the processor alone](scheda.jpg)

The computer starts out “knowing” nothing about this Commodore PET. The date comes from the camera. Pavia comes from the folder name, “2022-05-12 ctrlalt.museum Pavia - inaugurazione”, and the record says so. The name of the computer is added by SigLIP, marked “probable”: searching for “Commodore PET” brings up exactly this photo.

The moral is not very technological: name your folders well. It is the biggest gift you can give your archive.

## How long it takes

I measured on a 2019 laptop (Intel i9-9880H, 8 cores), without using the graphics card. The photos are the 17 demo ones repeated six times.

| Photos | How many | Speed |
|---|---|---|
| original, small | 102 | 7.1 and 7.3 photos per second (two runs) |
| enlarged to 4,000 pixels on the long side | 102 | 5.1 photos per second |

At that pace 10,000 photos would take about half an hour. It is an estimate, not a test: the photos are few and repeated, the large ones were enlarged rather than shot that way, and a slow external disk can change a lot.

## Where it gets things wrong

I checked the subjects of the 17 photos one by one.

- **Right**: Commodore PET, Apple IIc and the two Famicom photos, all marked “probable”.
- **Generic**: the Commodore 64 is just a “computer”.
- **Wrong**: an IBM 5114 became an “IBM PC 5150, probable”. They are two different IBM machines, and that “probable” should be taken seriously.
- **Empty**: for the oscilloscope and the nebula it wrote no subject at all.

This is a check by eye on a few photos, almost all of vintage computers: it is not an error rate. And there are no faces in the demo photos, so people counting is not put to the test here. A record can always be corrected by hand, and Labellula does not rewrite corrected ones.

## What you need

Labellula is free software for Windows, macOS and Linux. On computers that cannot run the large model, the processor is the automatic choice: no code is needed and the photos stay on your computer. The first time it downloads the models (about 210 MB for the subjects). On Intel Macs that only have Python 3.14 everything works except the subjects.

[Download Labellula](../../#scarica)
