# mathpix_download_texzip.py

import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("MATHPIX_APP_ID")
APP_KEY = os.getenv("MATHPIX_APP_KEY")

HEADERS = {
    "app_id": APP_ID,
    "app_key": APP_KEY
}

def poll_until_ready(pdf_id):
    import pprint
    status_url = f"https://api.mathpix.com/v3/pdf/{pdf_id}"
    print(f"⏳ Polling conversion status for PDF ID: {pdf_id}")

    while True:
        response = requests.get(status_url, headers=HEADERS)

        content_type = response.headers.get("Content-Type", "")
        print(f"[i] Content-Type: {content_type}")

        # If response is JSON
        if "application/json" in content_type:
            try:
                result = response.json()
                pprint.pprint(result)  # Print full JSON
            except Exception as e:
                print("[✗] Failed to decode JSON:", e)
                print("Raw response:\n", response.text)
                return False

            tex_status = result.get("status", {}).get("tex.zip", {}).get("status", "unknown")
            print("   - tex.zip status:", tex_status)

            if tex_status == "completed":
                print("[✓] Ready to download.")
                return True
            elif tex_status == "error":
                print("[✗] Mathpix error in JSON:", result)
                return False
            else:
                time.sleep(5)

        # If response is plain text
        else:
            print("[✗] Non-JSON response received:")
            print(response.text)  # This is the real clue
            return False




def download_tex_zip(pdf_id, output_path="output_texzip.zip"):
    url = f"https://api.mathpix.com/v3/pdf/{pdf_id}.tex"
    response = requests.get(url, headers=HEADERS)
    
    with open(output_path, "wb") as f:
        f.write(response.content)
    print(f"[↓] Saved .tex.zip to: {output_path}")

if __name__ == "__main__":
    pdf_id = input("Enter the pdf_id from previous step: ").strip()
    
    if poll_until_ready(pdf_id):
        download_tex_zip(pdf_id)
