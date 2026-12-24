from pathlib import Path          # dosya yollarıyla çalışma aracı

counts={}

folder = Path("data")             # data klasörünü gösteren yol
for path in folder.iterdir():     # klasörün içindeki her şey
    if path.is_file():            # alt klasörleri atla
        counts[path.suffix] = counts.get(path.suffix, 0) + 1

print(counts)