from pathlib import Path
import pandas as pd
from typing import Union
import mimetypes

# Optional imports for PDFs / DOCX
try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None

try:
    import docx
except ImportError:
    docx = None


def load_file(path: Union[str, Path]) -> Union[str, pd.DataFrame, bytes]:
    """
    Load a file and return its content based on type.

    Returns:
        - str: For text-based files (txt, pdf, docx)
        - pd.DataFrame: For CSV / Excel files
        - bytes: For images, audio, unknown binary files
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"{path} does not exist")

    # Determine MIME type
    mime_type, _ = mimetypes.guess_type(path)
    suffix = path.suffix.lower()

    # CSV or Excel
    if suffix in [".csv"]:
        return pd.read_csv(path)
    elif suffix in [".xls", ".xlsx"]:
        return pd.read_excel(path)

    # PDF
    elif suffix == ".pdf":
        if fitz is None:
            raise ImportError("PyMuPDF is required to read PDF files")
        text = ""
        with fitz.open(path) as doc:
            for page in doc:
                text += page.get_text()
        return text

    # DOCX
    elif suffix == ".docx":
        if docx is None:
            raise ImportError("python-docx is required to read DOCX files")
        doc = docx.Document(path)
        return "\n".join([p.text for p in doc.paragraphs])

    # Text
    elif suffix in [".txt", ".md"]:
        return path.read_text(errors="ignore")

    # Images / audio / binary
    else:
        return path.read_bytes()
