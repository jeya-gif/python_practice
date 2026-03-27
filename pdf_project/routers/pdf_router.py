from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse

from utils.file_handler import save_uploaded_file
from services.pdf_service import (
    get_pdf_properties, 
    split_pdf_page
)

router = APIRouter(
    prefix="/pdf", 
    tags=["PDF Operations"]
)

stored_file_path = None


@router.post("/upload")
def upload_pdf(file: UploadFile = File(...)):
    global stored_file_path

    if not file.filename.endswith(".pdf"):
        raise HTTPException(400, "Only PDF allowed")

    stored_file_path = save_uploaded_file(file)

    properties = get_pdf_properties(stored_file_path)

    return properties


@router.get("/split/{page_number}")
def split_page(page_number: int):
    global stored_file_path

    if not stored_file_path:
        raise HTTPException(400, "Upload PDF first")

    try:
        output_path = split_pdf_page(
            stored_file_path,
            page_number
        )

        return FileResponse(
            output_path,
            media_type="application/pdf",
            filename=f"page_{page_number}.pdf"
        )

    except Exception as e:
        raise HTTPException(500, str(e))
