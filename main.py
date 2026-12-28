# # from pathlib import Path          # dosya yollarıyla çalışma aracı

# # folder = Path("data")             # data klasörünü gösteren yol
# # for path in folder.iterdir():     # klasörün içindeki her şey
# #     if path.is_file():            # alt klasörleri atla
# #         print(path.name, path.suffix, path.stat().st_size)




# # from pathlib import Path

# # def read_text(path: Path) -> str:
# #     return path.read_text(encoding="utf-8")

# # text = read_text(Path("data/sample.txt"))
# # print(len(text))     # karakter sayısı (kelime sayısı değil)
# # print(text[:200])    # ilk 200 karakter

# # read_text(Path("nope.txt"))

# from pathlib import Path
# from pypdf import PdfReader

# def read_text(path: Path) -> str:
#     return path.read_text(encoding="utf-8")

# def read_pdf(path: Path) -> str:
#     reader = PdfReader(path)
#     pages = [page.extract_text() or "" for page in reader.pages]
#     return "\n".join(pages)

# for path in Path("data").iterdir():
#     try:
#         if path.suffix.lower() == ".pdf":
#             text = read_pdf(path)
#         elif path.suffix.lower() == ".txt":
#             text = read_text(path)
#         else:
#             continue
#         print(path.name, len(text))
#     except Exception as error:
#         print(f"Could not read {path.name}: {error}")

# from pathlib import Path
# from reader import load_folder

# for document in load_folder(Path("data")):
#     print(document.name, document.word_count())

import json
import sys
from pathlib import Path
from document import Document
from reader import load_folder


def save_json(documents: list[Document], output: Path) -> None:
    records = [document.to_dict() for document in documents]
    content = json.dumps(records, ensure_ascii=False, indent=2)
    output.write_text(content, encoding="utf-8")


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data")

    try:
        documents = load_folder(folder)
    except FileNotFoundError as error:
        sys.exit(str(error))

    save_json(documents, Path("output.json"))
    print(f"Saved {len(documents)} documents to output.json")


if __name__ == "__main__":
    main()