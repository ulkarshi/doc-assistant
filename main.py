# from pathlib import Path          # dosya yollarıyla çalışma aracı

# folder = Path("data")             # data klasörünü gösteren yol
# for path in folder.iterdir():     # klasörün içindeki her şey
#     if path.is_file():            # alt klasörleri atla
#         print(path.name, path.suffix, path.stat().st_size)




from pathlib import Path

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")

text = read_text(Path("data/sample.txt"))
print(len(text))     # karakter sayısı (kelime sayısı değil)
print(text[:200])    # ilk 200 karakter