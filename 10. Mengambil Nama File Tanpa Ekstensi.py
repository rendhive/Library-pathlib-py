from pathlib import Path

# Mengambil nama file tanpa ekstensi
file_path = Path('file_baru.txt')
print("Nama file tanpa ekstensi:", file_path.stem)

#Fungsi: Menampilkan nama file tanpa ekstensi.
#Kondisi: Ketika Anda perlu memanipulasi nama file saat bekerja dengan file yang memiliki ekstensi.