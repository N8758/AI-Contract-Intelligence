from pathlib import Path
import shutil
import uuid

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from backend.database.session import SessionLocal
from backend.models.contract import Contract
from backend.parser.extractor import DocumentExtractor


router = APIRouter()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".json",
    ".txt",
    ".eml",
    ".msg",
}

db = SessionLocal()


@router.post("/", status_code=status.HTTP_201_CREATED)
async def upload_file(file: UploadFile = File(...)):

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type."
        )

    unique_name = f"{uuid.uuid4()}{extension}"
    destination = UPLOAD_DIR / unique_name

    with destination.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    extractor = DocumentExtractor()

    result = extractor.extract(
        pdf_file=str(destination)
    )

    pdf_text = ""

    if result["success"]:
        pdf_text = result["contract"]["content"]

    


    contract = Contract(
        contract_number=f"CN-{uuid.uuid4().hex[:8]}",
        vendor_name="Unknown Vendor",
        contract_title=file.filename,
        contract_type="General",
        source_type="Upload",
        source_file=str(destination),
        owner="System",
        status="uploaded",
        approval_status="pending",
        review_status="not_reviewed",
        risk_level="Unknown",
        confidence_score=0.0,
        contract_value=0.0,
        currency="USD",
        summary=pdf_text,
        worker_output="",
        verifier_output="",
        notes="",
        prompt_injection_detected=False,
        exception_reason="",
    )

    db.add(contract)
    db.commit()
    db.refresh(contract)

    return {
        "success": True,
        "contract_id": str(contract.id),
        "original_filename": file.filename,
        "stored_filename": unique_name,
        "file_type": extension,
        "path": str(destination),
        "message": "File uploaded successfully."
    }


@router.get("/")
def list_uploaded_files():

    files = []

    for item in UPLOAD_DIR.iterdir():

        if item.is_file():

            files.append(
                {
                    "filename": item.name,
                    "size": item.stat().st_size,
                    "path": str(item),
                }
            )

    return {
        "success": True,
        "count": len(files),
        "files": files,
    }


@router.delete("/{filename}")
def delete_uploaded_file(filename: str):

    target = UPLOAD_DIR / filename

    if not target.exists():
        raise HTTPException(
            status_code=404,
            detail="File not found."
        )

    target.unlink()

    return {
        "success": True,
        "message": "File deleted successfully."
    }


@router.on_event("shutdown")
def shutdown():
    db.close()