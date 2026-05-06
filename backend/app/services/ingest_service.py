import pandas as pd
from pathlib import Path
from typing import Any


SUPPORTED_TEXT_SUFFIXES = {".txt", ".md", ".csv", ".docx", ".pptx", ".pdf"}


def process_csv(path: Path):
    df = pd.read_csv(path)
    summary = {
        'rows': int(df.shape[0]),
        'columns': int(df.shape[1]),
        'dtypes': {c: str(dtype) for c, dtype in df.dtypes.items()},
        'sample': df.head(5).to_dict(orient='records')
    }
    return summary


def csv_rows_as_documents(path: Path):
    df = pd.read_csv(path)
    documents = []

    for index, row in df.iterrows():
        row_dict = row.to_dict()
        text = (
            f"Transaction ID {row_dict.get('Transaction ID')}, "
            f"Date {row_dict.get('Date')}, "
            f"Customer {row_dict.get('Customer ID')}, "
            f"Gender {row_dict.get('Gender')}, "
            f"Age {row_dict.get('Age')}, "
            f"Category {row_dict.get('Product Category')}, "
            f"Quantity {row_dict.get('Quantity')}, "
            f"Price {row_dict.get('Price per Unit')}, "
            f"Total {row_dict.get('Total Amount')}"
        )
        documents.append({
            'id': str(row_dict.get('Transaction ID', index)),
            'text': text,
        })

    return documents


def _chunk_text(text: str, chunk_size: int = 1200, overlap: int = 150):
    cleaned = " ".join(text.split())
    if not cleaned:
        return []

    chunks = []
    start = 0
    while start < len(cleaned):
        end = min(len(cleaned), start + chunk_size)
        chunks.append(cleaned[start:end])
        if end >= len(cleaned):
            break
        start = max(0, end - overlap)
    return chunks


def extract_text_from_file(path: Path) -> str:
    suffix = path.suffix.lower()

    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="ignore")

    if suffix == ".csv":
        return pd.read_csv(path).to_csv(index=False)

    if suffix == ".docx":
        from docx import Document

        doc = Document(str(path))
        return "\n".join(paragraph.text for paragraph in doc.paragraphs if paragraph.text.strip())

    if suffix == ".pptx":
        from pptx import Presentation

        presentation = Presentation(str(path))
        lines = []
        for slide in presentation.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    lines.append(shape.text)
        return "\n".join(lines)

    if suffix == ".pdf":
        from pypdf import PdfReader

        reader = PdfReader(str(path))
        return "\n".join((page.extract_text() or "") for page in reader.pages)

    raise ValueError(f"Unsupported file type: {suffix}")


def file_to_documents(path: Path) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()

    if suffix == ".csv":
        return csv_rows_as_documents(path)

    text = extract_text_from_file(path)
    chunks = _chunk_text(text)
    return [
        {
            "id": f"{path.stem}-chunk-{index + 1}",
            "text": chunk,
        }
        for index, chunk in enumerate(chunks)
    ]
