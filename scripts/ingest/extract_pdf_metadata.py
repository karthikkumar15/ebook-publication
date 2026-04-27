from pathlib import Path


def extract_candidate_metadata(pdf_path: Path) -> dict:
    return {
        "sourcePdfPath": str(pdf_path),
        "candidateTitle": pdf_path.stem,
        "pageCount": 0,
        "rawText": "",
    }
