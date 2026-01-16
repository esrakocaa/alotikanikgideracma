import os
import shutil
import glob

source_dir = "/Users/esra/.gemini/antigravity/brain/f4ef91dd-e975-4330-93e2-61bdfd43af05"
dest_dir = "/Users/esra/.gemini/antigravity/scratch/alotikanik_gider_acma/images"

# Mapping from partial filename to target filename
mapping = {
    "hero_bg": "hero-bg.png",
    "servis_lavabo": "servis-lavabo.png",
    "servis_mutfak": "servis-mutfak.png",
    "servis_banyo": "servis-banyo.png",
    "servis_kacak": "servis-kacak.png",
    "servis_robot": "servis-robot.png",
    "servis_bina": "servis-bina.png",
    "servis_tesisat": "servis-tesisat.png",
    "servis_foseptik": "servis-foseptik.png",
    "hakkimizda": "hakkimizda.png",
    "galeri_1": "galeri-1.png",
    "galeri_2": "galeri-2.png"
}

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

files = glob.glob(os.path.join(source_dir, "*.png"))

for file_path in files:
    filename = os.path.basename(file_path)
    for key, target_name in mapping.items():
        if filename.startswith(key):
            shutil.copy(file_path, os.path.join(dest_dir, target_name))
            print(f"Copied {filename} to {target_name}")

# Handle missing gallery images by copying others
if os.path.exists(os.path.join(dest_dir, "servis-robot.png")):
    shutil.copy(os.path.join(dest_dir, "servis-robot.png"), os.path.join(dest_dir, "galeri-3.png"))
if os.path.exists(os.path.join(dest_dir, "servis-kacak.png")):
    shutil.copy(os.path.join(dest_dir, "servis-kacak.png"), os.path.join(dest_dir, "galeri-4.png"))
# Special handle for hakkimizda_v2 which we want to use hero-bg for
if os.path.exists(os.path.join(dest_dir, "hero-bg.png")):
    shutil.copy(os.path.join(dest_dir, "hero-bg.png"), os.path.join(dest_dir, "hakkimizda_v2.png"))

print("Images restored")
