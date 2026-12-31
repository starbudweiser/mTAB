# mTAB: user guide

Version 1.0.2 · macOS 14 or later · Apple Silicon · DESKTOP MAC TOOLKIT

mTAB is a window switcher. It shows every window of every app, with previews, search and up to nine shortcuts.

## Installation

1. Download `mTAB-<version>-macOS.zip` from the [Releases](https://github.com/starbudweiser/mTAB/releases) page.
2. Unzip it and move `mTAB.app` to Applications.
3. Open the app. The Settings window appears on the first launch.
4. In General, under Permissions, allow control of the Mac (shortcuts, actions), then Screen Recording (previews).

### Allow control of the Mac

On macOS 27.3 or later, a small panel shows the steps. Click "Open System Settings": the "System & App Protection Override" pane opens and the panel stays beside it.

1. Click +, then mTAB under "Recently Requested".
2. Choose "Override System Protections". "Choose Apps" is not enough: mTAB would not receive its shortcuts.
3. Accept each red warning, then click "Allow System & App Protection Override".
4. Enter your password if macOS asks for it.

Before macOS 27.3, turn mTAB on in System Settings > Privacy & Security > Accessibility. A permission given before updating to macOS 27.3 stays valid.

## The switcher

![The switcher in Thumbnails style](img/thumbs-en.png)

Two shortcuts are ready: ⌘⇥ for all windows, and ⌘ with the key above Tab for the active app's windows (its character depends on your keyboard). Keep ⌘ down, move, release. A very quick tap switches windows without showing the switcher, which opens on the pointer's screen.

| Key | Effect while open |
| --- | --- |
| ⇥ / ⇧⇥ | Next / previous window |
| ← → ↑ ↓ | Move around the grid |
| ↩ | Go to the window |
| Esc | Leave search, then close |
| S | Search |
| W | Close the window |
| M | Minimize or restore |
| F | Enter or leave full screen |
| H | Hide or show the app |
| Q | Quit the app |

With the mouse, hovering selects and clicking confirms. The buttons shown on hover close, minimize or go full screen. A click outside cancels.

### Search

Press S, then type part of a title or app name. Accents and capitals do not matter. ⌫ deletes.

![Search](img/search-en.png)

## Settings

### Appearance

![Appearance tab](img/look-en.png)

- Style: Thumbnails, App icons or Titles.
- Size: Small, Medium, Large or Auto, for thumbnails and icons.
- Theme: dark (default), light or system.
- Full size: shows the selected window in place, if it is on the current Space and neither minimized nor hidden.
- When you release the keys: switch window, or keep the switcher open.

### Controls

![Controls tab](img/controls-en.png)

Up to nine shortcuts, using ⌃, ⌥ or ⌘. Each filters apps, Spaces, screens, minimized windows and hidden apps. When a shortcut takes over ⌘⇥, the macOS switcher is disabled; it comes back if you delete the shortcut or quit mTAB.

The three-finger swipe, off by default, follows the first shortcut's filters and confirms 0.8 s after the last gesture. Set "Swipe between full-screen apps" to four fingers in System Settings > Trackpad.

### General

![General tab](img/general-en.png)

- Launch at login.
- System service: restarts after an unexpected stop, not after ⌘Q.
- Presence: Dock, menu bar (default) or both.
- Updates: daily check and automatic install after a signature check, or a manual check.

mTAB sends no data about your windows. Its only connection is checking for and downloading updates on GitHub.

### Exceptions

![Exceptions tab](img/exceptions-en.png)

For each app you can hide its windows or ignore the shortcuts while it is frontmost. By default, Finder windows are hidden, and common virtual machines and remote desktops keep their shortcuts. An app you add starts with its windows hidden.

## Command line

In General, copy the install command and paste it into Terminal (administrator password). It creates `/usr/local/bin/mtab`.

```sh
mtab --list          # windows as JSON: id, app, title, pid, minimized, hidden, space
mtab --focus <id>    # brings the window to the front
mtab --help
```

## Troubleshooting

| Problem | Check |
| --- | --- |
| The shortcut does nothing | Permission to control the Mac, the frontmost app's exception |
| No previews | Screen Recording permission |
| A window is missing | The shortcut's filters, the exceptions |
| Cannot find Settings | Open mTAB a second time |

## License

MIT, as is and without warranty. mTAB is inspired by AltTab and is not affiliated with its authors. Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
