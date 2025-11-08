from pathlib import Path

# Mengurutkan file di dalam direktori
directory = Path('.')
files_sorted = sorted(directory.glob('*'))  # Mengurutkan semua file
print("File yang diurutkan:", files_sorted)

#Fungsi: Mengurutkan daftar file dalam suatu direktori.
#Kondisi: Ketika Anda ingin menyajikan file dalam urutan tertentu.
