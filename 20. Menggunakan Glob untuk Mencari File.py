from pathlib import Path

# Mencari file dengan pola tertentu
directory = Path('.')
pattern = '*.txt'  # Contoh pola pencarian
found_files = list(directory.glob(pattern))
print("File yang ditemukan dengan pola '*.txt':", found_files)


#Fungsi: Mencari file dalam direktori menggunakan pattern glob.
#Kondisi: Ketika Anda ingin menemukan file berdasarkan pola pencarian tertentu.