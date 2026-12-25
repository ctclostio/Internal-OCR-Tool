import pytesseract
from pdf2image import convert_from_path
import os

def process_file(file_path):
    # Convert PDF to images
    images = convert_from_path(file_path)

    # Perform OCR on each image using pytesseract
    texts = [pytesseract.image_to_string(image) for image in images]

    # Create a new directory for this PDF, so pages of different runs never mix.
    # Windows drops trailing spaces and dots from folder names.
    name = os.path.splitext(os.path.basename(file_path))[0].rstrip(" .") or "document"
    output_dir = os.path.join("extracted_text", name)
    number = 2
    while os.path.exists(output_dir):
        output_dir = os.path.join("extracted_text", f"{name} ({number})")
        number += 1
    os.makedirs(output_dir)

    # Save the extracted text of each page to a file
    for i, text in enumerate(texts):
        output_file = os.path.join(output_dir, f"page_{i+1}.txt")
        with open(output_file, "w", encoding="utf-8") as file:
            file.write(text)

    print("OCR completed. Extracted text saved in a new folder in the 'extracted_text' directory.")
    return output_dir
