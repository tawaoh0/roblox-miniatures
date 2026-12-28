---
name: roblox-miniatures
description: Écrit des prompts prêts à coller dans une IA d'images (ChatGPT, Gemini, Midjourney…) pour les miniatures, bannières, vignettes et icônes de jeux Roblox, à partir de l'étude de 12 157 miniatures faite pour l'app Briquet et de 150 scènes classées par genre. Utilise cette skill dès que l'utilisateur demande une miniature, bannière, thumbnail, vignette, icône ou image de couverture Roblox, un prompt pour en faire une, des variantes à tester, une amélioration du taux de clic, ou veut corriger une image ratée par l'IA (trop chargée, fait trop IA, texte raté), même s'il ne dit pas « prompt ». Pas pour les sprites, cartes ou modèles 3D utilisés dans le jeu.
---

# Prompts de miniatures Roblox

But : une image comprise en une seconde sur un téléphone, qui donne envie de cliquer et montre
vraiment le jeu. Réponds en français, prompts en anglais (les IA d'images les suivent mieux).

## 1. Connaître le jeu

Il faut : le genre, ce que fait le joueur, l'objet vedette, l'ennemi ou l'obstacle, le style visuel.
Cherche d'abord dans le dossier du jeu s'il est accessible (`README`, `PLAN.md`, `docs/`, configs) et
dans la conversation. Ne demande que ce qui manque
et change l'image, en une seule fois. Sans réponse possible, avance et signale ce que tu as supposé.

Ne montre que ce qui existe dans le jeu, et n'écris que de vrais chiffres (chance, niveau) : une
image trompeuse amène des joueurs qui repartent aussitôt.

## 2. Choisir les idées

Lis `references/scenes/<genre>.md` : `rpg` `combat` `simulateur` `tycoon` `obby` `horreur` `survie`
`roleplay` `defense` `tir` `sport` `course` `fete` `puzzle` `mode`. Un jeu mixte : deux fichiers au plus.
Lis `references/etude.md` pour adapter au genre ou justifier un choix par des chiffres.

Prends les scènes qui collent à l'action réelle du jeu, pas les premières de la liste. Remplace
`{V:…}` (vedette), `{E:…}` (ennemi), `{W:…}` et `{F:…}` (objet ou adversaire lié à la scène) par
les éléments du jeu, et retire les accolades. Si `{W:}` ou `{F:}` n'a pas d'équivalent dans le jeu,
change de scène. Une scène inventée est bienvenue si elle montre mieux le jeu.

Par défaut : **4 miniatures et 1 icône**, avec des idées vraiment différentes (action, curiosité,
évolution, émotion…). Quatre fois la même scène recolorée n'apprend rien dans un test comparatif.

## 3. Écrire le prompt

Ce que l'étude et la pratique imposent :

- **Une idée, trois éléments au plus.** Une image chargée ne se lit pas sur un téléphone.
- **Sujet principal énorme**, près de la moitié de l'image ; il peut sortir du cadre.
- **Clair et saturé**, chaud contre froid (rouge/orange et bleu). Horreur et survie peuvent être
  sombres, mais le sujet reste éclairé.
- **Texte : aucun, ou 1 à 3 mots courts**, environ 5 % de l'image, jamais sur un visage. Pas le nom du jeu.
- **Héros par défaut : avatar « bacon »** en 3D Roblox. Si le jeu a une autre direction artistique,
  garde le héros en 3D et ses objets ou créatures dans le style du jeu, ou suis son choix.
- **Fond simple** : ciel bleu à rayons clairs et sol uni si la scène ne demande rien d'autre. Les
  étincelles, éclairs et lueurs partout sont ce qui « fait IA ».
- **Original** : aucun personnage, logo ou image d'un autre jeu, film ou anime. Pas de brainrot.

Décris des choses visibles (forme, couleur, taille, place, expression), pas des qualités : « epic,
amazing » n'aide pas l'IA. Répète la description complète du héros dans chaque prompt, car chacun
est collé dans une nouvelle conversation.

### Modèle 16:9

```
Create a professional Roblox game thumbnail, 16:9, 1920x1080, for a game about: [pitch].
Scene: [scène adaptée, avec placement gauche/droite, tailles et expression].
The hero: [description complète ; ligne à retirer si pas de héros].
Background: [décor simple], simple and slightly blurred so that the main subject stands out.
Light and colors: [lumière]. Strong contrast between the subject and the background, warm colors against cool colors. Bright, saturated image, never dull or murky.
Style: [style].
Text: only "[MOT]", in huge chunky rounded letters, white to yellow, very thick dark outline, slightly tilted, about 5% of the image, in the emptiest area, never over a face, perfectly spelled. No other words.
If images are attached, they show the real characters and objects of the game: keep their exact shapes, colors and outfits.
VERY SIMPLE: one single idea, three elements at most, main subject gigantic (it fills almost half of the image), strong and readable emotion, understood in one second on a phone. No sparks or lightning everywhere, no small details, no extra characters. Original characters and creatures, not from any existing anime, film or game. No logo, no watermark, no game interface, no frame. Nothing important in the bottom 12% or at the very edges.
```

- Sans texte : `No text at all, no letters, no numbers.`
- Horreur, survie, ou lumière sombre (`nuit`, `lave`, `toxique`) : remplace `Bright, saturated image, never dull or murky.` par
  `Dark mood, but the subject itself stays bright and readable.`
- Si la scène demande un éclair ou une foule, retire l'interdiction qui la contredit.

**Héros bacon** : `a classic blocky Roblox avatar: shiny brown wavy bacon-style hair, light grey blocky head, arms and hands, open black jacket over a blue t-shirt, dark jeans, light grey shoes`

**Styles**
- Roblox 3D (défaut) : `Typical popular Roblox game thumbnail, clean 3D render of blocky Roblox characters and simple objects, smooth plastic look, soft studio light, very bright saturated colors, thin white outline around the main elements.`
- Pixel art : `Clean high-quality pixel art, visible chunky pixels, limited saturated palette, thick white sticker outline with a thin dark edge around each element.`
- Anime : `Explosive anime key visual, sharp cel shading, thick black outlines, dramatic rim light, strong glow in one single color, deep blacks, extremely saturated colors.`
- Cartoon 2D : `Bold 2D cartoon illustration, thick clean outlines, exaggerated expressions, flat saturated colors with simple two-tone shading.`
- Horreur : `Dark cinematic 3D render with blocky Roblox characters, one single strong light source, deep shadows, light fog, mostly two colors.`

### Icône 1:1

Même modèle avec `Roblox game icon, square 1:1, 1024x1024`, sans la ligne des 12 % du bas : un
seul sujet en très gros plan (visage expressif ou objet vedette), fond uni vif, aucun texte.
L'étude ne portait pas sur les icônes : ne lui attribue pas de chiffre à leur sujet.

### Il veut poser son propre personnage après

Prends la ligne « Sans héros » de la scène, retire la ligne du héros et ajoute :
`Do not draw any main character: I will add mine afterwards. Keep a clear empty space [on the left / on the right / in the center], with visible ground under it and soft even light.`

## 4. Relire, puis répondre

Avant d'envoyer, vérifie chaque prompt : plus de crochets ni d'accolades, trois éléments au plus, un
seul sujet énorme, aucune consigne contradictoire, tout existe dans le jeu, texte de 3 mots au plus.

Pour chaque prompt : un titre, l'idée en une ligne, puis le prompt entier dans son propre bloc de code
(jamais « même chose que le 1 »). Termine par, brièvement :
- celui à essayer en premier, et pourquoi ;
- les 1 à 3 captures ou rendus du jeu à joindre ;
- une nouvelle conversation par image, puis un test de plusieurs miniatures sur Roblox.

Au-delà de 5 prompts, ou s'il travaille dans le dossier d'un jeu, écris-les aussi dans
`docs/PROMPTS_MINIATURES.md` du jeu (sans écraser un fichier existant).

## Corriger ou varier

Image ratée : `references/variantes.md` donne la phrase de correction à envoyer. Regarde l'image s'il
la joint et vise le défaut principal. Après deux refus de la même idée, change d'idée.
Pour décliner une idée qui marche : même action et même placement, change le lieu, la caméra et une
couleur d'accent (même fichier).

## Ce que les chiffres permettent de dire

L'étude décrit ce que font les jeux les plus joués ; elle ne prouve pas que cela attire des joueurs.
Ne promets jamais un taux de clic. Quand il donne un résultat réel (taux de clic, gagnant d'un test),
ajoute-le dans « Résultats réels » de `references/etude.md` : cela passe avant l'étude.
