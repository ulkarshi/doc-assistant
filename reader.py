from pathlib import Path
from pypdf import PdfReader
from document import Document


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def read_pdf(path: Path) -> str:
    reader = PdfReader(path)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)


def load_document(path: Path) -> Document | None:
    readers = {".txt": read_text, ".pdf": read_pdf}
    suffix = path.suffix.lower()

    if suffix not in readers:
        print(f"Skipped (unsupported): {path.name}")
        return None

    try:
        text = readers[suffix](path)
    except Exception as error:
        print(f"Could not read {path.name}: {error}")
        return None

    if not text.strip():
        print(f"Skipped (no text): {path.name}")
        return None

    return Document(path.name, suffix[1:], text)

def load_folder(folder: Path) -> list[Document]:
    if not folder.is_dir():
        raise FileNotFoundError(f"Folder not found: {folder}")

    documents = []

    for path in sorted(folder.iterdir()):
        if path.is_file():
            document = load_document(path)

            if document is not None:
                documents.append(document)

    return documents