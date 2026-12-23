# Sans carte graphique

Ce qu'un ordinateur ordinaire comprend de vos photos

Textes et analyse by Dino Baldi · Labellula 0.4.4 · essais de décembre 2026

Quand on parle d'intelligence artificielle appliquée aux photos, la première question est toujours la même : quelle carte graphique faut-il ? Pour faire rédiger un titre et une description, il en faut vraiment une. Mais une bonne partie de ce qui permet de retrouver une photo se passe de GPU : le processeur suffit.

![L'archive de démonstration dans Labellula : 17 photos, 17 fiches](archivio.jpg)

## Ce qu'écrit le processeur

Pour chaque photo, Labellula crée un fichier texte, la fiche, dans le dossier `_txt` à côté de l'image. Sans carte graphique, il remplit ces rubriques :

- **Lieu et période** : à partir du GPS et de la date de prise de vue ; à défaut, à partir du nom du dossier.
- **Occasion** : à partir du nom du dossier.
- **Personnes** : combien de visages reconnaissables il y a (un petit modèle appelé YuNet).
- **Sujets** : chien, fleurs, voiture, ordinateur… (SigLIP, un modèle qui compare l'image à des phrases).
- **Aspects photographiques** : orientation, résolution, netteté, exposition.

Chaque information indique sa provenance : « d'après EXIF », « d'après le dossier », « probable ». Il n'écrit ni titre, ni description, ni textes visibles, ni mots-clés : c'est le travail d'un modèle plus grand, sur une carte graphique à la maison ou, si vous le souhaitez, par le traitement à distance à crédits.

## Un exemple

![La fiche d'un Commodore PET écrite par le seul processeur](scheda.jpg)

De ce Commodore PET, l'ordinateur ne « sait » rien au départ. La date vient de l'appareil photo. Pavie vient du nom du dossier, « 2022-05-12 ctrlalt.museum Pavia - inaugurazione », et la fiche le précise. Le nom de l'ordinateur est ajouté par SigLIP, avec la mention « probable » : en cherchant « Commodore PET », c'est bien cette photo qui sort.

La morale est peu technologique : nommez bien vos dossiers. C'est le plus beau cadeau à faire à votre archive.

## Combien de temps il faut

J'ai mesuré sur un ordinateur portable de 2019 (Intel i9-9880H, 8 cœurs), sans utiliser la carte graphique. Les photos sont les 17 de démonstration répétées six fois.

| Photos | Nombre | Vitesse |
|---|---|---|
| originales, petites | 102 | 7,1 et 7,3 photos par seconde (deux essais) |
| agrandies à 4 000 pixels sur le grand côté | 102 | 5,1 photos par seconde |

À ce rythme, 10 000 photos demanderaient environ une demi-heure. C'est une estimation, pas un essai : les photos sont peu nombreuses et répétées, les grandes ont été agrandies et non prises ainsi, et un disque externe lent peut changer beaucoup de choses.

## Où il se trompe

J'ai vérifié les sujets des 17 photos un par un.

- **Justes** : Commodore PET, Apple IIc et les deux photos du Famicom, tous marqués « probable ».
- **Génériques** : le Commodore 64 n'est qu'un « ordinateur ».
- **Faux** : un IBM 5114 est devenu un « IBM PC 5150, probable ». Ce sont deux machines IBM différentes, et ce « probable » est à prendre au sérieux.
- **Vides** : pour l'oscilloscope et la nébuleuse, aucun sujet.

C'est un contrôle à l'œil sur peu de photos, presque toutes d'ordinateurs anciens : ce n'est pas un taux d'erreur. Et les photos de démonstration ne contiennent aucun visage : le comptage des personnes n'est donc pas mis à l'épreuve ici. La fiche peut toujours être corrigée à la main, et Labellula ne réécrit pas les fiches corrigées.

## Ce qu'il faut

Labellula est un logiciel libre pour Windows, macOS et Linux. Sur les ordinateurs qui ne peuvent pas faire tourner le grand modèle, le processeur est le choix automatique : aucun code n'est nécessaire et les photos restent sur l'ordinateur. La première fois, il télécharge les modèles (environ 210 Mo pour les sujets). Sur les Mac Intel qui n'ont que Python 3.14, tout fonctionne sauf les sujets.

[Télécharger Labellula](../../#scarica)
