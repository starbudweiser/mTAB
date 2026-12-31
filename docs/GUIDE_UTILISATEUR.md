# mTAB : guide de l'utilisateur

Version 1.0.2 · macOS 14 ou plus récent · Apple Silicon · DESKTOP MAC TOOLKIT

mTAB est un sélecteur de fenêtres. Il montre toutes les fenêtres de toutes les applis, avec aperçus, recherche et jusqu'à neuf raccourcis.

## Installation

1. Téléchargez `mTAB-<version>-macOS.zip` sur la page [Releases](https://github.com/starbudweiser/mTAB/releases).
2. Décompressez-le et glissez `mTAB.app` dans Applications.
3. Ouvrez l'appli. La fenêtre Réglages s'affiche au premier lancement.
4. Dans Général, carte Autorisations, autorisez le contrôle du Mac (raccourcis, actions) puis l'Enregistrement de l'écran (aperçus).

### Autoriser le contrôle du Mac

Avec macOS 27.3 ou plus récent, un petit panneau affiche les étapes. Cliquez sur « Ouvrir Réglages Système » : le volet « Ignorer les protections du système et des apps » s'ouvre et le panneau reste à côté.

1. Cliquez sur +, puis sur mTAB sous « Demande récente ».
2. Choisissez « Ignorer les protections système ». « Choisir des apps » ne suffit pas : mTAB ne recevrait pas ses raccourcis.
3. Validez chaque avertissement rouge, puis cliquez sur « Permettre d'ignorer les protections du système et des apps ».
4. Entrez votre mot de passe si macOS le demande.

Avant macOS 27.3, activez mTAB dans Réglages Système > Confidentialité et sécurité > Accessibilité. Une autorisation donnée avant la mise à jour vers macOS 27.3 reste valable.

## Le sélecteur

![Le sélecteur en style Vignettes](img/thumbs-fr.png)

Deux raccourcis sont prêts : ⌘⇥ pour toutes les fenêtres, et ⌘ avec la touche au-dessus de Tab pour les fenêtres de l'appli active (son caractère dépend du clavier). Gardez ⌘ enfoncé, avancez, relâchez. Une frappe très brève change de fenêtre sans afficher le sélecteur, qui s'ouvre sur l'écran du pointeur.

| Touche | Effet, sélecteur ouvert |
| --- | --- |
| ⇥ / ⇧⇥ | Fenêtre suivante / précédente |
| ← → ↑ ↓ | Se déplacer dans la grille |
| ↩ | Aller à la fenêtre |
| Échap | Quitter la recherche, puis fermer |
| S | Chercher |
| W | Fermer la fenêtre |
| M | Réduire ou rétablir |
| F | Plein écran, ou en sortir |
| H | Masquer ou afficher l'appli |
| Q | Quitter l'appli |

À la souris, le survol sélectionne et le clic valide. Les boutons qui apparaissent au survol ferment, réduisent ou passent en plein écran. Un clic à côté annule.

### Recherche

Tapez S, puis une partie du titre ou du nom de l'appli. Les accents et les majuscules ne comptent pas. ⌫ efface.

![La recherche](img/search-fr.png)

## Réglages

### Apparence

![Onglet Apparence](img/look-fr.png)

- Style : Vignettes, Icônes ou Titres.
- Taille : Petit, Moyen, Grand ou Auto, pour les vignettes et les icônes.
- Thème : sombre (par défaut), clair ou système.
- Taille réelle : montre la fenêtre sélectionnée à sa place, si elle est sur le Space actuel et ni réduite ni masquée.
- Au relâchement des touches : changer de fenêtre, ou garder le sélecteur ouvert.

### Contrôles

![Onglet Contrôles](img/controls-fr.png)

Jusqu'à neuf raccourcis, avec ⌃, ⌥ ou ⌘. Chacun filtre les applis, les Spaces, les écrans, les fenêtres réduites et les applis masquées. Quand un raccourci reprend ⌘⇥, le sélecteur de macOS est désactivé ; il revient si vous supprimez le raccourci ou quittez mTAB.

Le balayage à trois doigts, désactivé par défaut, suit les filtres du premier raccourci et valide 0,8 s après le dernier geste. Réglez « Balayer entre les apps en plein écran » sur quatre doigts dans Réglages Système > Trackpad.

### Général

![Onglet Général](img/general-fr.png)

- Lancement à l'ouverture de session.
- Service système : se relance après un arrêt inattendu, pas après ⌘Q.
- Présence : Dock, barre de menus (par défaut) ou les deux.
- Mises à jour : recherche quotidienne et installation automatique après contrôle de la signature, ou recherche à la main.

mTAB n'envoie aucune donnée sur vos fenêtres. Sa seule connexion est la recherche et le téléchargement des mises à jour sur GitHub.

### Exceptions

![Onglet Exceptions](img/exceptions-fr.png)

Pour chaque appli, vous pouvez masquer ses fenêtres ou ignorer les raccourcis quand elle est au premier plan. Par défaut, les fenêtres du Finder sont masquées et les machines virtuelles et bureaux à distance courants gardent leurs raccourcis. Une appli ajoutée a d'abord ses fenêtres masquées.

## Ligne de commande

Dans Général, copiez la commande d'installation et collez-la dans le Terminal (mot de passe administrateur). Elle crée `/usr/local/bin/mtab`.

```sh
mtab --list          # fenêtres en JSON : id, app, title, pid, minimized, hidden, space
mtab --focus <id>    # passe la fenêtre au premier plan
mtab --help
```

## Dépannage

| Problème | À vérifier |
| --- | --- |
| Le raccourci ne répond pas | Autorisation de contrôler le Mac, exception de l'appli au premier plan |
| Pas d'aperçus | Autorisation Enregistrement de l'écran |
| Une fenêtre manque | Filtres du raccourci, exceptions |
| Réglages introuvables | Ouvrez mTAB une seconde fois |

## Licence

MIT, en l'état et sans garantie. mTAB est inspiré d'AltTab, sans lien avec ses auteurs. Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
