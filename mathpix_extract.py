# mathpix_extract.py

import os
import time
import json
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("MATHPIX_APP_ID")
APP_KEY = os.getenv("MATHPIX_APP_KEY")

HEADERS = {
    "app_id": APP_ID,
    "app_key": APP_KEY,
    "Content-type": "application/json"
}

MATHPIX_URL = "https://api.mathpix.com/v3/text"

def send_image_to_mathpix(image_path):
    with open(image_path, "rb") as image_file:
        image_data = image_file.read()

    payload = {
        "src": f"data:image/png;base64,{image_data.encode('base64') if hasattr(image_data, 'encode') else image_data}",
        "formats": ["text", "latex_styled", "data"],
        "data_options": {
            "include_asciimath": True,
            "include_latex": True,
            "include_mathml": False
        },
        "ocr_options": {
            "math_inline_delimiters": ["$", "$"]
        },
        "skip_recrop": True,
        "rm_spaces": True
    }

    response = requests.post(MATHPIX_URL, headers=HEADERS, json=payload)
    response.raise_for_status()
    return response.json()

def process_all_pages(image_folder, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in sorted(os.listdir(image_folder)):
        if filename.endswith(".png"):
            image_path = os.path.join(image_folder, filename)
            print(f"[→] Sending {filename} to Mathpix...")

            try:
                result = send_image_to_mathpix(image_path)
                output_path = os.path.join(output_folder, filename.replace(".png", ".json"))
                with open(output_path, "w") as out_file:
                    json.dump(result, out_file, indent=2)

                print(f"[✓] Saved result to {output_path}")
            except Exception as e:
                print(f"[✗] Error processing {filename}: {e}")

            time.sleep(1)  # avoid hitting rate limit

if __name__ == "__main__":
    image_folder = "images/raw_pages"
    output_folder = "mathpix_output"

    process_all_pages(image_folder, output_folder)
