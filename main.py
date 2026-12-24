from pathlib import Path          # dosya yollarıyla çalışma aracı

folder = Path("data")             # data klasörünü gösteren yol
for path in folder.iterdir():     # klasörün içindeki her şey
    if path.is_file():            # alt klasörleri atla
        print(path.name, path.suffix, path.stat().st_size)