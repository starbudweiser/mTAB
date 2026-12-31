"""mTAB, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Un sélecteur de fenêtres pour Mac : toutes les fenêtres de toutes les applis, avec aperçus, recherche et jusqu'à neuf raccourcis.",
         "A window switcher for Mac: every window of every app, with previews, search and up to nine shortcuts."))
d.toc()

d.opener("1", ("Pourquoi mTAB", "Why mTAB"),
         ("Le ⌘⇥ de macOS passe d'une appli à l'autre. Quand une appli a cinq fenêtres ouvertes, il reste à trouver la bonne. mTAB montre directement les fenêtres.",
          "The macOS ⌘⇥ switches between apps. When one app has five windows open, you still have to find the right one. mTAB shows the windows themselves."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Une vignette par fenêtre", "One thumbnail per window")) +
      shot("thumbs", ("Fenêtres de démonstration. Les badges signalent une fenêtre réduite ou placée sur un autre Space.",
                      "Demonstration windows. Badges mark a minimized window or one on another Space.")) +
      text("Maintenez le raccourci, choisissez au clavier ou à la souris, relâchez : la fenêtre passe au premier plan, même si elle est réduite, masquée ou sur un autre Space. Par défaut, mTAB remplace le ⌘⇥ du système tant qu'il l'utilise.",
           "Hold the shortcut, choose with the keyboard or the mouse, release: the window comes to the front, even if it is minimized, hidden or on another Space. By default mTAB replaces the system ⌘⇥ while it is using it.") +
      stats([("9", ("raccourcis au plus", "shortcuts at most")), ("3", ("styles d'affichage", "display styles")), ("4", ("langues", "languages"))]),
      ("Présentation", "Overview"))

d.add(title(("Fonctions", "Features"), ("Ce que fait mTAB", "What mTAB does")) +
      cards([("Des filtres par raccourci", "Toutes les applis ou l'appli active, tous les Spaces ou le Space actuel, tous les écrans ou l'écran du pointeur, avec ou sans les fenêtres réduites et les applis masquées.",
              "Filters per shortcut", "All apps or the active app, all Spaces or the current one, all screens or the pointer's screen, with or without minimized windows and hidden apps."),
             ("Recherche", "Tapez une partie du titre ou du nom de l'appli. Les accents et les majuscules ne comptent pas.",
              "Search", "Type part of a title or an app name. Accents and capitals are ignored."),
             ("Actions sans changer de fenêtre", "Fermer, réduire, passer en plein écran, masquer ou quitter l'appli, depuis le sélecteur.",
              "Actions without switching", "Close, minimize, go full screen, hide or quit the app, from inside the switcher."),
             ("Exceptions", "Retirer les fenêtres d'une appli, ou laisser ses raccourcis à une machine virtuelle ou à un bureau à distance.",
              "Exceptions", "Leave an app's windows out, or let a virtual machine or remote desktop keep its own shortcuts.")]),
      ("Fonctions", "Features"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Trois gestes suffisent pour changer de fenêtre.", "Switching windows takes three moves."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("Trois gestes", "Three moves")) +
      steps([("<b>Maintenir ⌘ et taper ⇥.</b> Le sélecteur s'ouvre sur l'écran où se trouve le pointeur. La fenêtre précédente est déjà sélectionnée.",
              "<b>Hold ⌘ and press ⇥.</b> The switcher opens on the screen where the pointer is. The previous window is already selected."),
             ("<b>Choisir.</b> Retapez ⇥ (⇧ pour revenir en arrière), utilisez les flèches, pointez une vignette ou tapez S pour chercher.",
              "<b>Choose.</b> Press ⇥ again (⇧ to go back), use the arrow keys, point at a thumbnail or press S to search."),
             ("<b>Relâcher.</b> La fenêtre choisie passe devant. Échap annule.",
              "<b>Release.</b> The chosen window comes to the front. Esc cancels.")]) +
      shot("titles", ("Le style Titres, pour les listes longues.", "The Titles style, for long lists."), width="74%"),
      ("Fonctionnement", "How it works"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites de mTAB.", "Technical facts and limits."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Système", "macOS 14 ou plus, Apple Silicon"], ["System", "macOS 14 or later, Apple Silicon"]),
             (["Autorisations", "Contrôle du Mac et Enregistrement de l'écran"], ["Permissions", "Control of the Mac and Screen Recording"]),
             (["Langues", "français, anglais, espagnol, italien, selon la langue du système"], ["Languages", "French, English, Spanish, Italian, following the system language"]),
             (["Ligne de commande", "<code>mtab --list</code> et <code>mtab --focus &lt;id&gt;</code>"], ["Command line", "<code>mtab --list</code> and <code>mtab --focus &lt;id&gt;</code>"]),
             (["Distribution", "application signée et notarisée, mises à jour par GitHub"], ["Distribution", "signed and notarized app, updates through GitHub"])]) +
      h3(("Les limites", "Limits")) +
      bullets([("Sans l'autorisation de contrôler le Mac, les raccourcis ne répondent pas. Sans l'Enregistrement de l'écran, les vignettes montrent l'icône de l'appli.",
                "Without permission to control the Mac, the shortcuts do not respond. Without Screen Recording, thumbnails show the app icon."),
               ("L'aperçu en taille réelle ne concerne que les fenêtres visibles sur le Space actuel.",
                "The full-size preview only covers visible windows on the current Space."),
               ("mTAB s'appuie sur des fonctions non publiques de macOS : une mise à jour du système peut demander une mise à jour de l'appli.",
                "mTAB relies on private macOS functions, so a system update may require an app update."),
               ("Il est inspiré d'AltTab, sans lien avec ses auteurs.", "It is inspired by AltTab and is not affiliated with its authors.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mTAB fait partie du DESKTOP MAC TOOLKIT.", "mTAB is part of the DESKTOP MAC TOOLKIT.") +
      text("mTAB est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mTAB</b>.",
           "mTAB is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mTAB</b>.", tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, sans contrepartie, sur github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, with nothing expected in return, at github.com/sponsors/starbudweiser.")),
      ("Licence", "License"))
