# GameSafeLinker – move a game save folder and keep it working (Windows junction tool)

**Move a game's save folder somewhere else, and the game still finds its saves.** A tiny free Windows tool that moves any folder (savegames, mods, game data) and leaves a junction (symbolic folder link) behind, so you can sync saves to OneDrive, Dropbox or Google Drive, or free space on your system drive.

GameSafeLinker moves a folder to a new place and leaves a hidden Windows *junction* behind. The game keeps reading and writing its normal path, while the files really live in the new folder. This is handy for keeping saves in a cloud-synced folder, on a bigger drive, or in a tidy "Games" folder.

![How GameSafeLinker works: the game still saves to the old path, a hidden junction points to the real files in the new folder](docs/how-it-works.png)

## How to use it

| 1. Start the program | 2. Move a folder |
|---|---|
| ![The GameSafeLinker window with one Start button](docs/window.png) | ![Message after a successful move](docs/success.png) |
| Confirm the Windows administrator prompt, then click **Start**. | Choose the folder to move, then the target folder. The result shows where the files are now and where the link is. |

1. Start GameSafeLinker and confirm the administrator prompt.
2. Click **Start** and choose the folder you want to move (for example a game's save folder).
3. Choose the target folder (for example a cloud storage folder). The folder is moved there and a hidden link is left at the old location.

If the target already contains a folder with the same name, nothing is moved. If the link cannot be created, the folder is moved back, so the game never ends up without its saves.

## Examples

- **Cloud backup:** move `Documents\My Games\Skyline` into your OneDrive, Dropbox or Google Drive folder. Every save is backed up automatically.
- **Bigger drive:** move a huge mod or save folder from the system drive to another disk.
- **Tidy folders:** keep all your saves together in one `Games` folder.

## Undo it

The link is just a shortcut for Windows, so undoing is easy:

1. Delete the link (it is hidden, so turn on *Show hidden files* in Explorer, or use this command, which only removes the link and never the files):

   ```
   rmdir "C:\Users\You\Documents\My Games\Skyline"
   ```
2. Move the folder from the target back to its old place.

## Permissions and security

This program requires administrator rights to run. The Windows operating system restricts the creation of directory junctions to elevated users. Without these permissions, the tool cannot create the necessary folder links. The program only moves the one folder you choose and creates a hidden link at the old place.

## Available versions

| Format | File extension | Use case | Prerequisites |
| --- | --- | --- | --- |
| Source code | .pyw | Reviewing the code or running the script manually | Python environment installed |
| Standalone | .exe | Quick use without installing any development tools. Download it from the [latest release](../../releases/latest) | None |

Windows SmartScreen may warn because the .exe is not signed: click *More info*, then *Run anyway*.

## Frequently asked questions

**How do I move a game's save folder to OneDrive or Dropbox?**
Use GameSafeLinker: pick the save folder, pick the cloud folder. The folder is moved and a junction stays at the old path, so the game does not notice.

**What is a Windows junction?**
A directory link: a folder that points to another folder. Programs use the old path as normal, while the data lives in the new place.

**Is this the same as `mklink /J`?**
Yes, it does what `mklink /J` does, with a window instead of the command line, and it moves the folder back if the link cannot be created.

**Why does it ask for administrator rights?**
Creating the link needs them on many systems.

**Can I undo it?**
Yes, see *Undo it* above.

## How it works

A Windows junction acts like a transparent shortcut for folders. When a game saves progress to its standard folder, Windows automatically redirects the files to the target folder set by GameSafeLinker. This allows the files to be stored safely in a different location without modifying the game itself.

## License

[MIT License](LICENSE)

<sub>Keywords: move save game folder, relocate game saves, Windows junction tool, mklink /J GUI, symlink folder, sync savegames to OneDrive, Dropbox, Google Drive, move Documents My Games folder, free disk space, Windows 10, Windows 11.</sub>
