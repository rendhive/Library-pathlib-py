from pathlib import Path

# Mengambil daftar file dalam direktori
p = Path('.')
files = list(p.glob('*')) # Menyaring semua file di direktori
print("Daftar file dan direktori:", files)


#Fungsi: Mengambil dan menampilkan daftar file yang ada di direktori.
#Kondisi: Saat Anda perlu mengetahui isi dari direktori untuk pemeliharaan atau analisis.