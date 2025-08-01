# unzip_texzip.py

import zipfile
import os

def unzip_tex_zip(zip_path, extract_to="tex_extracted"):
    if not os.path.exists(extract_to):
        os.makedirs(extract_to)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_to)

    print(f"[✓] Extracted all files to: {extract_to}")

if __name__ == "__main__":
    unzip_tex_zip("output_texzip.zip")
