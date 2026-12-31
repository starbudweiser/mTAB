"""mTAB, document « Guide de l'utilisateur » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Installation, sélecteur, raccourcis, réglages, exceptions et ligne de commande.",
         "Installation, the switcher, shortcuts, settings, exceptions and the command line."))
d.toc()

d.opener("1", ("Prise en main", "Getting started"),
         ("Installer mTAB et lui donner ses deux autorisations.", "Install mTAB and give it its two permissions."),
         "start.jpg", ("Démarrer", "Start"))

d.add(title(("Démarrer", "Start"), ("Installation", "Installation")) +
      steps([("Téléchargez <code>mTAB-&lt;version&gt;-macOS.zip</code> depuis <b>github.com/starbudweiser/mTAB/releases</b>.",
              "Download <code>mTAB-&lt;version&gt;-macOS.zip</code> from <b>github.com/starbudweiser/mTAB/releases</b>."),
             ("Décompressez-le et glissez <code>mTAB.app</code> dans le dossier Applications.",
              "Unzip it and move <code>mTAB.app</code> to your Applications folder."),
             ("Ouvrez l'appli. Au premier lancement, la fenêtre Réglages s'affiche.",
              "Open the app. On the first launch, the Settings window appears."),
             ("Dans <b>Général</b>, carte <b>Autorisations</b>, cliquez sur Autoriser pour le contrôle du Mac (un panneau donne les étapes) puis pour l'Enregistrement de l'écran.",
              "In <b>General</b>, under <b>Permissions</b>, click Allow for control of the Mac (a panel gives the steps), then for Screen Recording.")]) +
      shot("general", ("Démarrage et autorisations.", "Startup and permissions."), width="82%"),
      ("Démarrer", "Start"))

d.opener("2", ("Le sélecteur", "The switcher"),
         ("Ouvrir, choisir, chercher et agir sur les fenêtres.", "Open it, choose, search and act on windows."),
         "use.jpg", ("Sélecteur", "Switcher"), right=True)

d.add(title(("Sélecteur", "Switcher"), ("Changer de fenêtre", "Switching windows")) +
      shot("thumbs", ("Le style Vignettes, avec des fenêtres de démonstration.", "The Thumbnails style, with demonstration windows.")) +
      text("Deux raccourcis sont prêts : <kbd>⌘⇥</kbd> pour toutes les fenêtres, et <kbd>⌘</kbd> avec la touche au-dessus de Tab pour les fenêtres de l'appli active (son caractère dépend du clavier). Gardez la touche de modification enfoncée, avancez, puis relâchez. Une frappe très brève change de fenêtre sans afficher le sélecteur.",
           "Two shortcuts are ready: <kbd>⌘⇥</kbd> for all windows, and <kbd>⌘</kbd> with the key above Tab for the active app's windows (its character depends on your keyboard). Keep the modifier down, move, then release. A very quick tap switches windows without showing the switcher.", tags=True),
      ("Sélecteur", "Switcher"))

d.add(title(("Sélecteur", "Switcher"), ("Les touches", "Keys")) +
      table((["Touche", "Effet, sélecteur ouvert"], ["Key", "Effect while open"]),
            [(["⇥ / ⇧⇥", "Fenêtre suivante / précédente"], ["⇥ / ⇧⇥", "Next / previous window"]),
             (["← → ↑ ↓", "Se déplacer dans la grille"], ["← → ↑ ↓", "Move around the grid"]),
             (["↩", "Aller à la fenêtre"], ["↩", "Go to the window"]),
             (["Échap", "Quitter la recherche, puis fermer le sélecteur"], ["Esc", "Leave search, then close the switcher"]),
             (["S", "Chercher"], ["S", "Search"]),
             (["W", "Fermer la fenêtre"], ["W", "Close the window"]),
             (["M", "Réduire ou rétablir"], ["M", "Minimize or restore"]),
             (["F", "Plein écran, ou en sortir"], ["F", "Enter or leave full screen"]),
             (["H", "Masquer ou afficher l'appli"], ["H", "Hide or show the app"]),
             (["Q", "Quitter l'appli"], ["Q", "Quit the app"])]) +
      note(("À la souris : survolez pour sélectionner, cliquez pour y aller. Les boutons au survol ferment, réduisent ou passent en plein écran. Un clic à côté annule.",
            "With the mouse: hover to select, click to go. The buttons shown on hover close, minimize or go full screen. A click outside cancels.")),
      ("Sélecteur", "Switcher"))

d.add(title(("Sélecteur", "Switcher"), ("Chercher", "Searching")) +
      shot("search", ("La recherche filtre les fenêtres à mesure que vous tapez.", "Search narrows the windows as you type.")) +
      text("Tapez <kbd>S</kbd>, puis une partie du titre ou du nom de l'appli, sans vous soucier des accents ni des majuscules. <kbd>⌫</kbd> efface. Le premier résultat est sélectionné.",
           "Press <kbd>S</kbd>, then type part of a title or app name; accents and capitals do not matter. <kbd>⌫</kbd> deletes. The first result is selected."),
      ("Sélecteur", "Switcher"))

d.opener("3", ("Réglages", "Settings"),
         ("Apparence, raccourcis, démarrage et exceptions.", "Appearance, shortcuts, startup and exceptions."),
         "settings.jpg", ("Réglages", "Settings"))

d.add(title(("Apparence", "Appearance"), ("Style et comportement", "Style and behavior")) +
      shot("look", ("L'onglet Apparence.", "The Appearance tab."), width="88%") +
      bullets([("<b>Style</b> : Vignettes, Icônes ou Titres.", "<b>Style</b>: Thumbnails, App icons or Titles."),
               ("<b>Taille</b> : Petit, Moyen, Grand ou Auto, pour les vignettes et les icônes.", "<b>Size</b>: Small, Medium, Large or Auto, for thumbnails and icons."),
               ("<b>Thème</b> : sombre (par défaut), clair ou celui du système.", "<b>Theme</b>: dark (default), light or the system's."),
               ("<b>Taille réelle</b> : montre la fenêtre sélectionnée à sa place, si elle est sur le Space actuel et ni réduite ni masquée.",
                "<b>Full size</b>: shows the selected window in place, if it is on the current Space and neither minimized nor hidden."),
               ("<b>Relâcher les touches</b> : changer de fenêtre, ou garder le sélecteur ouvert jusqu'à ↩, un clic ou Échap.",
                "<b>Releasing the keys</b>: switch window, or keep the switcher open until ↩, a click or Esc.")]),
      ("Réglages", "Settings"))

d.add(title(("Apparence", "Appearance"), ("Le style Icônes", "The App icons style")) +
      shot("icons", ("Le titre et l'appli de la fenêtre sélectionnée s'affichent sous la rangée.", "The selected window's title and app appear under the row.")) +
      text("Le style Titres affiche une ligne par fenêtre, avec le nom de l'appli et ses badges : Réduite, Masquée, Plein écran ou le numéro du Space.",
           "The Titles style shows one line per window, with the app name and its badges: Minimized, Hidden, Full screen or the Space number."),
      ("Réglages", "Settings"))

d.add(title(("Contrôles", "Controls"), ("Les raccourcis", "Shortcuts")) +
      shot("controls", ("L'onglet Contrôles.", "The Controls tab."), width="82%") +
      text("Jusqu'à neuf raccourcis. <b>Modifier les touches</b> attend une combinaison avec ⌃, ⌥ ou ⌘ (Échap annule). Chacun a ses filtres : applis, Spaces, écrans, fenêtres réduites et applis masquées.",
           "Up to nine shortcuts. <b>Change keys</b> waits for a combination with ⌃, ⌥ or ⌘ (Esc cancels). Each has its own filters: apps, Spaces, screens, minimized windows and hidden apps."),
      ("Réglages", "Settings"))

d.add(title(("Contrôles", "Controls"), ("Balayage et ⌘⇥ du système", "Swipe and the system ⌘⇥")) +
      h3(("Balayage à trois doigts", "Three-finger swipe")) +
      text("Désactivé par défaut. Il fait défiler les fenêtres selon les filtres du premier raccourci et valide 0,8 s après le dernier geste. Dans Réglages Système > Trackpad, réglez « Balayer entre les apps en plein écran » sur quatre doigts.",
           "Off by default. It steps through windows using the first shortcut's filters and confirms 0.8 s after the last gesture. In System Settings > Trackpad, set “Swipe between full-screen apps” to four fingers.") +
      h3(("Le sélecteur du système", "The system switcher")) +
      text("Quand un raccourci mTAB reprend ⌘⇥ ou ⌘ avec la touche au-dessus de Tab, celui de macOS est désactivé. Il revient quand vous supprimez ce raccourci ou quittez mTAB.",
           "When an mTAB shortcut takes over ⌘⇥ or ⌘ with the key above Tab, the macOS one is disabled. It comes back when you delete that shortcut or quit mTAB."),
      ("Réglages", "Settings"))

d.add(title(("Général", "General"), ("Démarrage et mises à jour", "Startup and updates")) +
      bullets([("<b>Lancer mTAB à l'ouverture de session</b>.", "<b>Launch mTAB at login</b>."),
               ("<b>Service système</b> : démarre avec la session et se relance après un arrêt inattendu. ⌘Q ne le relance pas.",
                "<b>System service</b>: starts with your session and restarts after an unexpected stop. ⌘Q does not restart it."),
               ("<b>Présence</b> : Dock, barre de menus (par défaut) ou les deux. Le menu de l'icône ouvre les Réglages, À propos et Quitter.",
                "<b>Presence</b>: Dock, menu bar (default) or both. The icon's menu opens Settings, About and Quit."),
               ("<b>Mises à jour</b> : recherche quotidienne et installation automatique, après contrôle de la signature, jamais pendant que le sélecteur est ouvert. Un bouton lance la recherche à la main.",
                "<b>Updates</b>: daily check and automatic install, after a signature check, never while the switcher is open. A button checks on demand.")]) +
      note(("mTAB n'envoie aucune donnée sur vos fenêtres. Sa seule connexion est la recherche et le téléchargement des mises à jour sur GitHub.",
            "mTAB sends no data about your windows. Its only connection is checking for and downloading updates on GitHub.")),
      ("Réglages", "Settings"))

d.add(title(("Exceptions", "Exceptions"), ("Applis à part", "Special cases")) +
      shot("exceptions", ("L'onglet Exceptions.", "The Exceptions tab."), width="80%") +
      text("Par défaut, les fenêtres du Finder sont masquées, et les raccourcis sont ignorés quand une machine virtuelle ou un bureau à distance est au premier plan. Une appli ajoutée a d'abord ses fenêtres masquées.",
           "By default, Finder windows are hidden, and the shortcuts are ignored while a virtual machine or remote desktop is frontmost. An app you add starts with its windows hidden."),
      ("Réglages", "Settings"))

d.opener("4", ("Ligne de commande et dépannage", "Command line and troubleshooting"),
         ("Piloter mTAB depuis le terminal et régler les problèmes courants.", "Drive mTAB from the terminal and fix common problems."),
         "how.jpg", ("Terminal", "Terminal"), right=True)

d.add(title(("Terminal", "Terminal"), ("La commande mtab", "The mtab command")) +
      text("Dans <b>Général</b>, <b>Copier la commande d'installation</b>, puis collez-la dans le Terminal. Elle crée le lien <code>/usr/local/bin/mtab</code> (mot de passe administrateur demandé).",
           "In <b>General</b>, click <b>Copy the install command</b> and paste it into Terminal. It creates the <code>/usr/local/bin/mtab</code> link (an administrator password is required).") +
      table((["Commande", "Résultat"], ["Command", "Result"]),
            [(["<code>mtab --list</code>", "Liste les fenêtres en JSON : id, app, title, pid, minimized, hidden, space"], ["<code>mtab --list</code>", "Lists windows as JSON: id, app, title, pid, minimized, hidden, space"]),
             (["<code>mtab --focus &lt;id&gt;</code>", "Passe la fenêtre au premier plan"], ["<code>mtab --focus &lt;id&gt;</code>", "Brings the window to the front"]),
             (["<code>mtab --help</code>", "Affiche l'aide"], ["<code>mtab --help</code>", "Shows help"])]) +
      h3(("Dépannage", "Troubleshooting")) +
      table((["Problème", "À vérifier"], ["Problem", "Check"]),
            [(["Le raccourci ne répond pas", "L'autorisation de contrôler le Mac, et l'exception de l'appli au premier plan"], ["The shortcut does nothing", "The permission to control the Mac, and the frontmost app's exception"]),
             (["Vignettes sans aperçu", "L'autorisation Enregistrement de l'écran"], ["No window previews", "The Screen Recording permission"]),
             (["Une fenêtre manque", "Les filtres du raccourci et les exceptions"], ["A window is missing", "The shortcut's filters and the exceptions"]),
             (["Réglages introuvables", "Ouvrez mTAB une seconde fois : la fenêtre Réglages s'affiche"], ["Cannot find Settings", "Open mTAB a second time: the Settings window appears"])]),
      ("Terminal", "Terminal"))

d.chapter("5", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mTAB fait partie du DESKTOP MAC TOOLKIT.", "mTAB is part of the DESKTOP MAC TOOLKIT.") +
      shot("about", ("La fenêtre À propos.", "The About window."), width="44%") +
      text("Licence MIT, en l'état et sans garantie. Code source : <b>github.com/starbudweiser/mTAB</b>. Soutien facultatif : github.com/sponsors/starbudweiser.",
           "MIT license, as is and without warranty. Source code: <b>github.com/starbudweiser/mTAB</b>. Optional support: github.com/sponsors/starbudweiser."),
      ("Licence", "License"))
