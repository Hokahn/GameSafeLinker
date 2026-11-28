import os
import sys
import ctypes
import shutil
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox


def run_as_admin():
    """Return True if already elevated, otherwise restart elevated and return False."""
    if ctypes.windll.shell32.IsUserAnAdmin():
        return True
    # quote every argument so paths with spaces survive the restart
    args = sys.argv[1:] if getattr(sys, "frozen", False) else sys.argv
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, subprocess.list2cmdline(args), None, 1)
    return False


def link_folder(source, target_parent):
    """Move `source` into `target_parent` and leave a hidden junction at the old place.
    Returns (ok, message)."""
    source = os.path.normpath(source)
    target_parent = os.path.normpath(target_parent)
    destination = os.path.join(target_parent, os.path.basename(source))

    if not os.path.isdir(source):
        return False, f"The folder does not exist:\n{source}"
    if os.path.normcase(destination) == os.path.normcase(source):
        return False, "The target folder is the folder's current location."
    if os.path.normcase(target_parent + os.sep).startswith(os.path.normcase(source + os.sep)):
        return False, "The target folder cannot be inside the folder you want to move."
    if os.path.exists(destination):
        return False, (f"The target already contains a folder with this name:\n{destination}\n\n"
                       "Nothing was moved. Rename or remove it first.")

    shutil.move(source, destination)
    result = subprocess.run(["cmd", "/c", "mklink", "/J", source, destination], capture_output=True, encoding="oem", errors="replace")  # cmd prints in the OEM code page
    if result.returncode != 0:
        # undo the move so the game still finds its files
        shutil.move(destination, source)
        return False, f"Could not create the link, the folder was moved back.\n\n{result.stdout}{result.stderr}".strip()

    subprocess.run(["attrib", "+h", "+s", "/L", source], capture_output=True)
    return True, f"Moved to:\n{destination}\n\nThe old location now links there:\n{source}"


def create_hidden_junction():
    source = filedialog.askdirectory(title="Choose the folder to move")
    if not source:
        return
    target_parent = filedialog.askdirectory(title="Choose the target folder")
    if not target_parent:
        return
    try:
        ok, message = link_folder(source, target_parent)
    except Exception as e:
        ok, message = False, str(e)
    (messagebox.showinfo if ok else messagebox.showerror)("Success" if ok else "Error", message)


if __name__ == "__main__":
    if run_as_admin():
        root = tk.Tk()
        root.title("GameSafeLinker")
        root.geometry("400x150")

        tk.Label(root, text="Move a folder and leave a hidden link behind", pady=10).pack()
        tk.Button(root, text="Start", command=create_hidden_junction, height=2, width=30).pack(pady=20)

        root.mainloop()
