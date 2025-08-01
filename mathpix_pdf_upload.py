# mathpix_pdf_upload.py

import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("MATHPIX_APP_ID")
APP_KEY = os.getenv("MATHPIX_APP_KEY")

HEADERS = {
    "app_id": APP_ID,
    "app_key": APP_KEY
}

def upload_pdf(pdf_path):
    url = "https://api.mathpix.com/v3/pdf"

    options = {
        "conversion_formats": {
            "tex.zip": True
        },
        "format": "latex_styled"
    }

    with open(pdf_path, "rb") as f:
        files = {
            "file": f
        }
        data = {
            "options_json": json.dumps(options)
        }

        response = requests.post(url, headers=HEADERS, files=files, data=data)
        print("[✓] Upload Response:")
        print(response.text)
        return response.json().get("pdf_id")

if __name__ == "__main__":
    pdf_id = upload_pdf("jee_math.pdf")
    print("→ Your pdf_id:", pdf_id)
