import os
from pypdf import PdfReader, PdfWriter

OUTPUT_FOLDER = "outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def get_pdf_properties(file_path):
    reader = PdfReader(file_path)

    size = os.path.getsize(file_path)

    return {
        "file_name": os.path.basename(file_path),
        "file_size_kb": round(size / 1024, 2),
        "total_pages": len(reader.pages),
        "format": "PDF"
    }


def split_pdf_page(file_path, page_number):
    reader = PdfReader(file_path)

    if page_number < 1 or page_number > len(reader.pages):
        raise ValueError("Invalid page number")

    writer = PdfWriter()
    writer.add_page(reader.pages[page_number - 1])

    output_file = f"page_{page_number}.pdf"
    output_path = os.path.join(OUTPUT_FOLDER, output_file)

    with open(output_path, "wb") as f:
        writer.write(f)

    return output_path
