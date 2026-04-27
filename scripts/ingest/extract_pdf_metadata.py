from pathlib import Path


def extract_candidate_metadata(pdf_path: Path) -> dict:
    file_size_bytes = pdf_path.stat().st_size if pdf_path.exists() else 0
    return {
        "sourcePdfPath": str(pdf_path),
        "candidateTitle": pdf_path.stem,
        "pageCount": None,
        "fileSizeBytes": file_size_bytes,
        "rawText": "",
    }
