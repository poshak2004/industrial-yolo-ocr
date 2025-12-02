from pdf2image import convert_from_path
import os

PDF_DIR = "data/raw/pdfs"
IMG_DIR = "data/raw/images"

os.makedirs(IMG_DIR, exist_ok=True)

pdf_files = [f for f in os.listdir(PDF_DIR) if f.lower().endswith(".pdf")]

count = 0

for file in pdf_files:
    pdf_path = os.path.join(PDF_DIR, file)
    images = convert_from_path(pdf_path, dpi=200)

    base = os.path.splitext(file)[0]
    for i, img in enumerate(images):
        img_name = f"{base}_page_{i+1}.jpg"
        img.save(os.path.join(IMG_DIR, img_name), "JPEG")
        count += 1

print(f"✅ Converted {count} pages from {len(pdf_files)} PDFs.")
