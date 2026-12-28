---
name: roblox-miniatures
description: Écrit des prompts prêts à coller dans une IA d'images pour les miniatures, bannières et icônes de jeux Roblox (150 scènes par genre, étude de 12 157 miniatures). À utiliser dès qu'on demande une miniature, thumbnail, bannière ou icône Roblox, des variantes, un meilleur taux de clic, ou de corriger une image ratée par l'IA. Pas pour les sprites ou modèles 3D du jeu.
argument-hint: "[jeu ou idée]"
---

# Prompts de miniatures Roblox

But : une image comprise en une seconde sur un téléphone, qui montre vraiment le jeu.
Réponds en français. Un script écrit les prompts complets : ne les rédige pas et ne les recopie pas
dans la réponse, c'est ce qui coûte le plus cher.

Si `references/perso.md` existe, lis-le : préférences de l'utilisateur, prioritaires.

## 1. Le jeu
Il faut le genre, l'action du joueur, l'objet vedette, l'ennemi, le style. S'ils ne sont pas dans la
conversation, lis seulement le début du `PLAN.md` ou `README` du jeu. Une seule question groupée si une
info essentielle manque ; sinon suppose et signale-le. Uniquement ce qui existe dans le jeu, et de vrais chiffres.

## 2. Les idées
`python3 <skill>/scripts/prompt.py --scenes <genre>` donne 10 scènes en liste courte (deux genres au plus) :
rpg combat simulateur tycoon obby horreur survie roleplay defense tir sport course fete puzzle mode

Chaque genre a aussi son **style visuel** (`references/styles.md`), appliqué automatiquement : ne mets pas
du bacon 3D partout. `--styles` résume les genres, `--styles <genre>` montre ses deux rendus. En plus des
genres ci-dessus : aventure, social. Prends le style 2 s'il ressemble davantage au vrai jeu.

Par défaut 4 miniatures et 1 icône, aux idées vraiment différentes (action, curiosité, évolution,
émotion), choisies pour coller à l'action réelle du jeu. Scène inventée si elle montre mieux le jeu.

## 3. Les prompts
```bash
python3 <skill>/scripts/prompt.py -o <dossier>/PROMPTS_MINIATURES.md <<'JSON'
{"jeu": "Nom", "genre": "simulateur", "pitch": "stealing monsters from a sleeping giant",
 "objets": {"giant": "a funny giant with lavender skin and a blue nightcap"},
 "images": [
  {"base": "simulateur/3", "V": "a golden skeleton dragon", "E": "{giant}", "joindre": "giant.png"},
  {"titre": "Ne bouge plus", "idee": "Le géant ouvre les yeux.", "lumiere": "lave", "texte": "DON'T MOVE!",
   "scene": "The head of {giant} fills the right half, staring down. On the left, the hero, tiny, frozen on one leg, terrified."},
  {"titre": "Icône", "format": "icone", "fond": "plain bright yellow", "scene": "Extreme close-up of {giant}, one eye wide open."}]}
JSON
```
Valeurs en anglais, sauf `jeu`, `titre`, `idee`, `joindre`. `<dossier>` : `docs/` du jeu, sinon le dossier courant.

- `base` reprend scène, texte et lumière ; `V` `E` `W` `F` remplacent ses éléments. Tout champ peut être redéfini (`"texte": ""` = sans texte) ; adapte `titre` et `idee` au jeu.
- `genre` : toujours le donner, il choisit le style de toutes les images (sinon celui de la `base`).
- Corps Roblox : le script impose des bras en blocs, sans doigts, dans tous les styles. N'écris donc jamais « fingers », « palm » ou « muscular », mais « square block hand ». `"corps": "libre"` retire la règle, seulement si l'utilisateur le demande.
- `objets` : une description écrite une fois, réutilisée avec `{nom}`.
- Facultatif : `heros` (défaut : celui du genre, sinon avatar « bacon »), `style` (`rpg/2`, un autre genre, roblox, pixel, anime, cartoon, ou libre), `fond`, `camera`, `lumiere` (azur soir nuit lave jade magie neige ville toxique).
- `"sans_heros": "on the left"` laisse la place d'un personnage ajouté après. Avec une `base`, seulement celles marquées « sans héros possible ».

Pour écrire une scène : une idée, trois éléments au plus, sujet énorme (près de la moitié de l'image),
placement et expression visibles, « the hero » pour le joueur, 1 à 3 mots de texte ou aucun. Pas de mots
vagues (« epic »), ni d'étincelles partout, ni de personnage d'une autre œuvre.

Le script affiche les scènes finales et des alertes (`!`). Corrige celles qui sonnent faux ; il n'écrase
jamais un fichier, donc supprime ta version ratée avant de relancer.

## 4. La réponse
Courte : lien du fichier, une ligne par idée, celle à essayer en premier, les captures à joindre.
S'il veut un prompt : `prompt.py --copier <fichier> <n>` le met dans son presse-papiers.

## Autres demandes
- **Image ratée ou variante** : `references/variantes.md` (phrases de correction, lieux, caméras). Après deux refus, change d'idée.
- **Chiffres par genre ou question sur l'étude** : `references/etude.md`. Elle décrit les jeux populaires sans prouver ce qui fait cliquer : ne promets jamais un taux de clic.
- **Résultat réel donné par l'utilisateur** : une ligne dans `references/perso.md` (crée-le au besoin).
