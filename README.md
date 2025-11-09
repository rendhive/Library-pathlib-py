# Library-pathlib-py
Pathlib — Cara Modern Ngolah Path di Python

pathlib adalah pustaka standar Python yang menyediakan class Path untuk bekerja dengan file dan direktori. Dibanding os.path, modul ini lebih bersih, lebih intuitif, dan lebih objektif.


---

Kenapa Pakai pathlib?

• Sintaks lebih rapi dan mudah dibaca
• Operasi path terasa natural karena berbasis objek
• Bisa dipakai lintas OS tanpa pusing format path
• Fitur lengkap mulai dari ngecek file, nulis, baca, sampai manipulasi folder


---

Contoh Dasar

from pathlib import Path

path = Path("example.txt")
print(path.exists())       # Cek apakah file ada
print(path.name)           # Nama file
print(path.suffix)         # Ekstensi
print(path.parent)         # Folder tempat file berada


---

Baca & Tulis File

from pathlib import Path

file = Path("data.txt")

# Nulis file
data = "Halo dari pathlib!"
file.write_text(data)

# Baca file
print(file.read_text())


---

Bikin Folder

from pathlib import Path

folder = Path("workspace/new_folder")
folder.mkdir(parents=True, exist_ok=True)


---

Iterasi File dan Folder

from pathlib import Path

root = Path(".")

for item in root.iterdir():
    print(item)

Atau hanya file dengan ekstensi tertentu:

for file in root.glob("*.py"):
    print(file)


---

Gabung Path (lebih enak daripada os.path)

from pathlib import Path

base = Path("/home/user")
full = base / "documents" / "file.txt"
print(full)


---

Kapan Harus Pindah ke pathlib?

• Kalau mau kode lebih rapi dan modern
• Kalau capek ngurusin tanda slash yang beda-beda antar OS
• Kalau perlu bekerja sering dengan struktur file dan direktori
• Kalau mau manipulasi path dengan cara yang lebih aman dan terstruktur


---

pathlib intinya bikin hidup lebih gampang saat ngurusin filesystem. Clean, modern, dan jelas.
