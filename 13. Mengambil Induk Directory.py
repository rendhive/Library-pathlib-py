from pathlib import Path

# Mengambil direktori induk
file_path = Path('file_baru.txt')
parent_dir = file_path.parent
print("Direktori induk:", parent_dir)

#Fungsi: Mengambil path direktori induk dari file.
#Kondisi: Untuk navigasi atau pengolahan file dalam direktori yang lebih tinggi.