# Qui est sur cette photo ?

L'arbre généalogique de Labellula : un nom donné une fois, retrouvé dans toute l'archive

Textes et analyse by Dino Baldi · Labellula 0.4.4 · essais de décembre 2026

L'ordinateur sait dire qu'il y a trois visages sur une photo. Il ignore que ce sont votre mère, votre fils et le cousin qu'on ne voit qu'à Noël. Vous pouvez le lui apprendre, sans qu'un seul visage sorte de chez vous.

![Un arbre de famille inventé pour l'exemple : sept personnes, trois générations](albero.jpg)

## D'abord les personnes

Labellula pose des questions simples, une à la fois : vous, votre conjoint, les enfants, les parents, les frères et sœurs, les grands-parents, les autres. Un nom et une année de naissance suffisent. Il en sort l'arbre, avec la parenté calculée par rapport à vous. La famille est inventée et les visages sont générés par ordinateur avec [thispersondoesnotexist.com](https://thispersondoesnotexist.com/) : aucune de ces personnes n'existe.

## Puis les visages

- **Chercher les visages** : il examine toutes les photos, avec le seul processeur.
- **Qui est-ce ?** : il vous montre des groupes de visages ressemblants et vous donnez le nom, une fois par groupe. Les inconnus sont marqués comme ne faisant pas partie de la famille.
- **Vérifier** : il vous demande de confirmer les cas dont il est le moins sûr.
- **Mettre à jour les fiches** : au bas de chaque fiche apparaît qui est là, avec la parenté et l'âge à la date de la photo.

Une ligne de fiche a cette forme : « Personnes reconnues : Dario (fils, 9 ans) ». On peut alors chercher par nom ou par parenté.

![L'écran « Chi è? » (Qui est-ce ?), en italien : huit visages d'un même groupe et les noms à choisir](chi.jpg)

Dans cet essai : 51 photos, 54 visages trouvés, 7 groupes. Sept réponses et chaque visage avait un nom, sans erreur. C'est un essai facile : les photos de chaque personne viennent d'une seule image générée, légèrement modifiée en inclinaison et en lumière. Il montre le fonctionnement, pas la précision sur de vraies photos.

## Ce qu'il faut savoir

- Les noms ne vont que dans les fiches existantes : les photos doivent d'abord être décrites, et le processeur suffit.
- La reconnaissance peut se tromper : c'est pourquoi il y a une étape de vérification.
- Avec des dizaines de milliers de photos, la première recherche des visages prend des heures. On peut l'arrêter et la reprendre.
- « Qui est-ce ? » ne propose un groupe que lorsqu'il réunit au moins six visages de la même personne dans deux dossiers ou plus.

## Les visages, c'est sérieux

Ce sont des données biométriques. Arbre, visages et confirmations restent dans un dossier sur votre ordinateur, ne partent jamais, même avec le traitement à distance, et pour tout effacer il suffit de supprimer le dossier. C'est prévu pour les photos de votre famille : pour celles d'autres personnes, il faut d'abord leur consentement.

[Télécharger Labellula](../../#scarica)
