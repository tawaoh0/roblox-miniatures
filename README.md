# roblox-miniatures

Skill pour Claude qui écrit des prompts de miniatures et d'icônes Roblox, prêts à coller dans une IA d'images.

*A Claude skill that writes ready-to-paste image prompts for Roblox thumbnails and icons. Instructions are in French, prompts are in English.*

## Contenu

- **Une méthode** : une seule idée, trois éléments au plus, un sujet énorme, peu de texte.
- **150 scènes** classées en 15 genres (RPG, simulateur, tycoon, obby, horreur…).
- **Un style visuel par genre** : 17 genres, deux rendus chacun, choisis automatiquement.
- **Une étude de 12 157 miniatures** de 2 653 jeux Roblox, avec les chiffres par genre.
- **Des variantes et des phrases de correction** pour les images ratées.

L'étude décrit ce que font les jeux les plus joués. Elle ne garantit pas un taux de clic.

## Installation (Claude Code)

```bash
git clone https://github.com/tawaoh0/roblox-miniatures.git ~/.claude/skills/roblox-miniatures
```

Puis demande : « Fais-moi des miniatures pour mon jeu de pêche », ou tape `/roblox-miniatures mon jeu de pêche`.

Les prompts sont assemblés par un petit script (Python 3, rien à installer) : Claude écrit peu, donc la skill consomme peu.

Tes préférences et tes taux de clic vont dans `references/perso.md`, qui reste sur ta machine.

---

Étude et scènes issues de l'app Briquet. Projet indépendant, non affilié à Roblox Corporation.
