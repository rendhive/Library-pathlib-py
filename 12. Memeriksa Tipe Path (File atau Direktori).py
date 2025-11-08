from pathlib import Path

# Memeriksa apakah path adalah file atau direktori
p = Path('.')
if p.is_file():
    print(f"{p} adalah file.")
elif p.is_dir():
    print(f"{p} adalah direktori.")

#Fungsi: Memeriksa tipe dari path yang diberikan.
#Kondisi: Ketika perlu menentukan apakah path adalah file atau direktori sebelum mengambil tindakan.