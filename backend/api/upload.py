import os
from pathlib import Path
import shutil
import uuid

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.contract import Contract
from backend.parser.extractor import DocumentExtractor
from backend.middleware.auth import get_organization_context


router = APIRouter()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".json",
    ".txt",
    ".eml",
}

@router.post("/", status_code=status.HTTP_201_CREATED)
def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    organization_context=Depends(get_organization_context),
):
    user_id, organization_id = organization_context
    destination = None

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type."
        )

    max_size = int(os.getenv("MAX_FILE_SIZE", "10485760"))
    header = file.file.read(5)
    file.file.seek(0)
    if extension == ".pdf" and header != b"%PDF-":
        raise HTTPException(status_code=400, detail="Invalid PDF file content.")

    file.file.seek(0, 2)
    size = file.file.tell()
    file.file.seek(0)
    if size > max_size:
        raise HTTPException(status_code=413, detail="File exceeds the configured size limit.")

    unique_name = f"{uuid.uuid4()}{extension}"
    destination = UPLOAD_DIR / unique_name

    with destination.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer, length=1024 * 1024)
    extractor = DocumentExtractor()

    result = extractor.extract(
        pdf_file=str(destination) if extension == ".pdf" else None,
        email_file=str(destination) if extension == ".eml" else None,
        json_file=str(destination) if extension == ".json" else None,
    )
    if extension == ".txt":
        try:
            text = destination.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = destination.read_text(encoding="utf-8", errors="replace")
        if not text.strip():
            destination.unlink(missing_ok=True)
            raise HTTPException(status_code=400, detail="Empty TXT file.")
        pdf_text = text
    elif result["success"]:
        if extension == ".pdf":
            pdf_text = result["contract"].get("content", "")
        elif extension == ".json":
            pdf_text = str(result.get("metadata", {}))
        elif extension == ".eml":
            pdf_text = str(result.get("email", {}))
        else:
            pdf_text = ""
    else:
        destination.unlink(missing_ok=True)
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Document validation or extraction failed.",
        )

    if not pdf_text.strip():
        destination.unlink(missing_ok=True)
        db.rollback()
        raise HTTPException(status_code=400, detail="The uploaded document contains no extractable text.")

    


    contract = Contract(
        organization_id=organization_id,
        owner_id=user_id,
        created_by=user_id,
        updated_by=user_id,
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

    try:
        db.add(contract)
        db.commit()
        db.refresh(contract)
    except Exception:
        db.rollback()
        if destination and destination.exists():
            destination.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail="Unable to save the uploaded contract.")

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
