from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from app.services.ingest_service import process_csv, file_to_documents
from app.services.rag_service import upsert_documents, index_size
from app.services.analytics_service import load_dataset, build_overview

router = APIRouter()


@router.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    allowed_suffixes = {'.csv', '.txt', '.md', '.docx', '.pptx', '.pdf'}
    suffix = Path(file.filename).suffix.lower()
    if suffix not in allowed_suffixes:
        raise HTTPException(status_code=400, detail='Supported file types are CSV, TXT, MD, DOCX, PPTX, and PDF')
    try:
        data_dir = Path(__file__).resolve().parents[2] / 'data'
        data_dir.mkdir(parents=True, exist_ok=True)
        dest = data_dir / file.filename
        with dest.open('wb') as f:
            content = await file.read()
            f.write(content)

        docs = file_to_documents(dest)
        if not docs:
            raise HTTPException(status_code=400, detail='No text could be extracted from the uploaded file')

        upsert_documents(docs)

        response = {
            "status": "ok",
            "file_type": suffix.lstrip('.'),
            "indexed_rows": index_size(),
            "document_count": len(docs),
        }

        if suffix == '.csv':
            summary = process_csv(dest)
            load_dataset(dest)
            overview = build_overview()
            response.update({"summary": summary, "overview": overview})

        return response
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f'Ingest failed: {exc}') from exc
