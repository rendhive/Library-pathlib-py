from pathlib import Path

# Membuat pohon direktori
dir_path = Path('folder_utama/folder_selanjutnya')
dir_path.mkdir(parents=True, exist_ok=True)
print(f"Pohon direktori '{dir_path}' telah dibuat.")

#Fungsi: Membuat pohon direktori secara rekursif.
#Kondisi: Saat menyiapkan struktur direktori yang kompleks untuk penyimpanan data.