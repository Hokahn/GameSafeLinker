# GameSafeLinker: move a game save folder and keep it working

GameSafeLinker moves a folder to a new place and leaves a Windows junction at the old path. The game still reads and writes its normal path, but the files live in the new folder. Use it to keep saves in OneDrive, Dropbox or Google Drive, on a bigger drive, or in one tidy Games folder.

![How GameSafeLinker works: the game still saves to the old path, a hidden junction points to the real files in the new folder](docs/how-it-works.png)

## Install

1. Download `GameSafeLinker.exe` from the [latest release](../../releases/latest).
2. Start it. If Windows SmartScreen warns you (the file is not signed), click More info, then Run anyway.
3. Confirm the administrator prompt. Windows allows only administrators to create junctions.

You can also run the source file `GameSafeLinker.pyw` with Python.

## Move a folder

| 1. Start the program | 2. Move a folder |
|---|---|
| ![The GameSafeLinker window with one Start button](docs/window.png) | ![Message after a successful move](docs/success.png) |

1. Click Start.
2. Choose the folder to move, for example a game's save folder.
3. Choose the target folder, for example a folder in your cloud storage.

The program moves the folder and leaves a hidden link at the old place. The result message shows where the files are now.

If the target already holds a folder with the same name, nothing moves. If the program can't create the link, it moves the folder back. The game never loses its saves.

## Examples

Move `Documents\My Games\Skyline` into your OneDrive folder, and OneDrive backs up every save. Move a large mod folder from the system drive to a second disk. Collect all your saves in one `Games` folder.

## Undo it

1. Delete the link. The link is hidden, so use this command. It removes only the link and never the files.

   ```
   rmdir "C:\Users\You\Documents\My Games\Skyline"
   ```
2. Move the folder from the target back to its old place.

## Frequently asked questions

### How do I move a game's save folder to OneDrive or Dropbox?

Pick the save folder, then pick the cloud folder. The program moves the folder and leaves a junction. The game doesn't notice the change.

### What is a Windows junction?

A junction is a folder that points to another folder. Programs use the old path as before, and Windows redirects them to the new place.

### Is this the same as mklink /J?

Yes. It does what `mklink /J` does, in a window instead of the command line. It also moves the folder back if the link fails.

### Why does it need administrator rights?

Windows allows only elevated users to create directory junctions on many systems. The program touches only the one folder you choose.

## License

[MIT License](LICENSE)

<sub>Keywords: move save game folder, relocate game saves, Windows junction tool, mklink /J GUI, symlink folder, sync savegames to OneDrive, Dropbox, Google Drive, move Documents My Games folder, free disk space, Windows 10, Windows 11.</sub>
