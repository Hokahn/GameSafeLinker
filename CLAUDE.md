# Notes for further development: GameSafeLinker

One file, `GameSafeLinker.pyw` (tkinter, Windows). It restarts itself as administrator, moves a folder and creates a junction with `mklink /J`. If the link fails, it moves the folder back. Keep that rollback.

## Build and release

`pyinstaller --onefile --noconsole GameSafeLinker.pyw`, then release `GameSafeLinker.exe`.

There are no automated tests. Test with two temporary folders, never with real save games.

## Rules for this repository

- It is public (MIT). Publish only under the name Hokahn. Before every push, check files, images and built programs for real names, e-mail addresses and local user paths. Remove image metadata.
- Commit as `Hokahn <101795462+Hokahn@users.noreply.github.com>`.
- README text is plain English: short sentences, active voice, no dashes or semicolons.
- The owner writes in German (Swiss spelling) and likes to see a sketch or picture before a larger change.
