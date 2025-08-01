import os
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("MATHPIX_APP_ID")
APP_KEY = os.getenv("MATHPIX_APP_KEY")

HEADERS = {
    "app_id": APP_ID,
    "app_key": APP_KEY
}

def download_tex_zip(pdf_id, output_path="output_texzip.zip"):
    url = f"https://api.mathpix.com/v3/pdf/{pdf_id}.tex"
    response = requests.get(url, headers=HEADERS)
    
    if response.status_code == 200:
        with open(output_path, "wb") as f:
            f.write(response.content)
        print(f"[↓] Downloaded to {output_path}")
    else:
        print("[✗] Download failed:", response.text)

if __name__ == "__main__":
    pdf_id = input("Enter pdf_id to download .tex.zip: ").strip()
    download_tex_zip(pdf_id)
