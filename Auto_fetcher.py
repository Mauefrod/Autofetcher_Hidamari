#!/usr/bin/env python3
import os
import shutil
import subprocess
import time

def hidamari_running():
    try:
        subprocess.check_output(["pgrep", "-f", "hidamari"])
        return True
    except subprocess.CalledProcessError:
        return False

def sync_wallpapers():
    steam_workshop_dir = "/home/mauefrod/snap/steam/common/.local/share/Steam/steamapps/workshop/content/431960"
    hidamari_wallpapers_dir = "/home/mauefrod/Videos/Hidamari"
    os.makedirs(hidamari_wallpapers_dir, exist_ok=True)
    valid_extensions = {".mp4"}
    
    for item_id in os.listdir(steam_workshop_dir):
        item_path = os.path.join(steam_workshop_dir, item_id)
        if os.path.isdir(item_path):
            for root, dirs, files in os.walk(item_path):
                for file in files:
                    ext = os.path.splitext(file)[1].lower()
                    if ext in valid_extensions:
                        src = os.path.join(root, file)
                        dst = os.path.join(hidamari_wallpapers_dir, f"{item_id}_{file}")
                        if not os.path.exists(dst):
                            shutil.copy2(src, dst)
                            print(f"Copied: {file} from {item_id}")

if __name__ == "__main__":
    while True:
        if hidamari_running():
            print("Syncing...")
            sync_wallpapers()
        else:
            print("Hidamari not running")
     
        time.sleep(30)
