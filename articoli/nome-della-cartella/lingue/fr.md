# Le nom du dossier vaut de l'or

Comment Labellula décide où et quand une photo a été prise

Textes et analyse by Dino Baldi · Labellula 0.4.4 · essais de décembre 2026

« DCIM », « 100APPLE », « Nouveau dossier (3) ». Ou bien « 2022-05-12 ctrlalt.museum Pavia - inaugurazione ». La photo à l'intérieur est la même, mais dans le second cas quelqu'un a déjà fait la moitié du catalogage. J'ai placé la même image dans des dossiers différents pour voir ce qui change dans sa fiche.

![La photo de l'essai : un Commodore 64](c64.jpg)

## Trois témoins

Pour le lieu et la date, Labellula écoute, dans l'ordre de la confiance qu'il leur accorde :

- **Le GPS** de la photo, comparé à une liste de localités présente sur l'ordinateur.
- **La date de l'appareil**, écrite dans le fichier (EXIF).
- **Le nom du dossier**, et à défaut le nom du fichier.

La fiche dit toujours qui a parlé : « d'après le GPS », « d'après EXIF », « d'après le dossier ».

## L'essai

La photo porte la date de l'appareil (12 mai 2022) et aucun GPS. Je l'ai copiée dans plusieurs dossiers et j'ai laissé travailler le seul processeur.

| Dossier | Lieu | Occasion |
|---|---|---|
| DCIM/100APPLE | impossible à déterminer | Commodore (d'après le nom du fichier) |
| Canon | impossible à déterminer | Commodore (d'après le nom du fichier) |
| Casa | impossible à déterminer | Casa |
| 2022-05-12 ctrlalt.museum Pavia - inaugurazione | Pavie (d'après le dossier) | ctrlalt.museum Pavia - inaugurazione |
| 2024-02-04 Torino - fiera | Turin (d'après le dossier) | Torino - fiera |

La ligne « Canon » paraît banale et ne l'est pas : Canon est aussi une commune française. Labellula connaît les marques les plus courantes et ne les prend pas pour des lieux. C'est l'un des premiers testeurs qui l'avait signalé.

## Quand les témoins se contredisent

Dans le dossier « 2024-02-04 Torino - fiera » (« fiera » veut dire foire), la date du nom ne correspond pas à celle de l'appareil. Labellula garde la date EXIF et note en bas de la fiche que les deux se contredisent : l'horloge était peut-être fausse, ou la photo a été classée plus tard.

Ensuite, j'ai ajouté à une copie un GPS artificiel, à Pavie, et je l'ai mise dans « 2022-05-12 gita a Torino » (sortie à Turin). Le GPS l'a emporté : lieu Pavie, occasion « gita a Torino ». Ici, le nom du dossier raconte l'événement et non l'endroit.

## Où l'on peut se tromper

- Sans GPS, le lieu du dossier est cru. Si une photo prise à Pavie atterrit par erreur dans « Torino - fiera », la fiche dira Turin. Dans la dernière ligne, le lieu est marqué « présumé ».
- La date de l'appareil l'emporte sur le nom : si l'horloge est fausse, la fiche est fausse.
- Un dossier comme « Casa » (maison) devient une occasion, mais ne dit pas où.
- Ce sont quelques essais construits exprès, pas une mesure sur une vraie archive.

## Ce qu'il vaut mieux faire

Un nom avec **date, lieu et occasion** coûte dix secondes : « 2026-08-14 Genève - vacances ». Inutile de refaire l'archive : il suffit de commencer par les prochains.

[Télécharger Labellula](../../#scarica)
