import os
import sys
import shutil
import ctypes

def is_admin():
    return ctypes.windll.shell32.IsUserAnAdmin()

if not is_admin():
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, " ".join(sys.argv), None, 1
    )
    sys.exit()

user = os.environ.get("USERPROFILE")

paths = [
    "C:\Windows\Temp",
    f"{user}\AppData\Local\Temp",
    "C:\Windows\Prefetch",
    "C:\Windows\SoftwareDistribution\Download"
]

def CacheRemover3000(filePath):
    with os.scandir(filePath) as cacheFiles:
        for i in cacheFiles:
            try:
                if i.is_file():
                    os.remove(i.path)
                    print(f"Removed {i.name}")
                elif i.is_dir():
                    shutil.rmtree(i.path)
                    print(f"Removed folder {i.name}")
            except PermissionError:
                print(f"{i.name} is running (skipped).")
    print(f"Cleared {filePath}")

for path in paths:
    try:
        CacheRemover3000(path)
    except Exception as e:
        print(f"Error on {path}: {e}")

input("Done! Enter anything to exit.")