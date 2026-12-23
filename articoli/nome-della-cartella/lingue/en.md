# The folder name is worth gold

How Labellula decides where and when a photo was taken

Text and analysis by Dino Baldi · Labellula 0.4.4 · tests from December 2026

“DCIM”, “100APPLE”, “New folder (3)”. Or “2022-05-12 ctrlalt.museum Pavia - inaugurazione”. The photo inside is the same, but in the second case someone has already done half of the cataloguing. I tried putting the same image in different folders to see what changes in its record.

![The test photo: a Commodore 64](c64.jpg)

## Three witnesses

For place and date Labellula listens to these, in order of how much it trusts them:

- **The GPS** of the photo, compared with a list of places stored on the computer.
- **The camera date**, written in the file (EXIF).
- **The folder name**, and failing anything else the file name.

The record always says who spoke: “from GPS”, “from EXIF”, “from the folder”.

## The test

The photo has the camera date (12 May 2022) and no GPS. I copied it into several folders and let the processor alone do the work.

| Folder | Place | Occasion |
|---|---|---|
| DCIM/100APPLE | cannot be determined | Commodore (from the file name) |
| Canon | cannot be determined | Commodore (from the file name) |
| Casa | cannot be determined | Casa |
| 2022-05-12 ctrlalt.museum Pavia - inaugurazione | Pavia (from the folder) | ctrlalt.museum Pavia - inaugurazione |
| 2024-02-04 Torino - fiera | Torino (from the folder) | Torino - fiera |

The “Canon” row looks trivial and is not: Canon is also a French town. Labellula knows the most common brands and does not mistake them for places. One of the first testers reported it.

## When the witnesses disagree

In the folder “2024-02-04 Torino - fiera” (“fiera” means fair) the date in the name does not match the camera's. Labellula keeps the EXIF date and notes at the bottom of the record that the two disagree: perhaps the clock was wrong, perhaps the photo was filed later.

Then I added an artificial GPS position in Pavia to one copy and put it in “2022-05-12 gita a Torino” (a trip to Turin). The GPS won: place Pavia, occasion “gita a Torino”. In this case the folder name tells the event, not the spot.

## Where it can go wrong

- Without GPS, the place in the folder name is believed. If a photo taken in Pavia ends up by mistake in “Torino - fiera”, the record will say Torino. In the bottom line the place is marked “presumed”.
- The camera date beats the name: if the clock is wrong, the record is wrong.
- A folder like “Casa” (home) becomes an occasion, but does not say where.
- These are a few purpose-built tests, not a measurement on a real archive.

## What is worth doing

A name with **date, place and occasion** costs ten seconds: “2026-08-14 Geneva - holiday”. No need to redo the archive: just start with the next ones.

[Download Labellula](../../#scarica)
