# pdf_to_images.py

import os
from pdf2image import convert_from_path

def convert_pdf_to_images(pdf_path, output_folder, dpi=300):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    pages = convert_from_path(pdf_path, dpi=dpi)
    image_paths = []

    for i, page in enumerate(pages):
        image_path = os.path.join(output_folder, f"page_{i+1}.png")
        page.save(image_path, "PNG")
        image_paths.append(image_path)

    return image_paths

if __name__ == "__main__":
    pdf_path = "jee_math.pdf"  # make sure this PDF is in your project folder
    output_folder = "images/raw_pages"
    
    images = convert_pdf_to_images(pdf_path, output_folder)
    print(f"[✓] Converted {len(images)} pages to images.")
    for path in images:
        print("  -", path)
