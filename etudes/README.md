# Maxime Mangold Architect — Étude 02

La maquette compare trois modes de consultation pour la même sélection de projets. Le modèle fonctionne hors ligne avec une édition locale. La page à la racine du dépôt reste la première étude.

## Générer une maquette

Depuis la racine de ce dépôt, avec Python 3.9 ou supérieur, indiquer le chemin du dossier privé de l’édition et le fichier de sortie.

```sh
python3 etudes/build.py ../edition ../maquette.html
```

Ouvrir ensuite le fichier HTML dans un navigateur. Les photos et dessins sont intégrés dans le fichier, qui doit donc rester privé tant que les droits ne sont pas validés. Les films choisis dans le navigateur restent en mémoire jusqu’à la fermeture ou l’actualisation de la page. Pour un film encodé dans un format incompatible avec le navigateur, utiliser un export MP4 en H.264.

## Structure d’une édition

Le dossier local contient `edition.json` et un dossier `images` de fichiers WebP nommés par numéro, par exemple `1.webp`. Conserver cette édition hors du dépôt public.

- Chaque entrée de `projects` réunit le code, le nom, le lieu, la période, le programme, le texte, les crédits et une liste de couples [numéro unique, légende].
- `covers` donne la couverture de chaque projet dans l’ordre du tableau.
- `atlas` indique le numéro et la largeur sur douze colonnes. La composition mobile utilise des groupes de trois.
- `sequence` propose des paires d’images appartenant au même projet.
- Les quatre entrées de `fields` relient un fragment du texte, une notion et un numéro d’image.
- `drawings` contient les numéros des dessins à conserver en entier dans la grille.
- `films` référence les paires associées aux projets disposant d’un lecteur de film local.

Les touches fléchées font défiler les documents. Échap revient à la vue précédente. Dans une fiche, cliquer au centre de l’image pour l’agrandir ou sur les côtés pour changer de document.

Les clés de texte de `office` sont `intro`, `bio`, `research` et `address`. Le modèle intègre des gabarits d’Atlas pour six rangées de trois documents. Pour affiner la composition, régler le nombre de colonnes par document dans le fichier de l’édition et les hauteurs de rangée dans les styles.
