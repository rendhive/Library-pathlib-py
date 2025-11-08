from pathlib import Path

# Menyaring file berdasarkan ekstensi
directory = Path('.')
txt_files = list(directory.glob('*.txt'))
print("File dengan ekstensi .txt:", txt_files)

#Fungsi: Menyaring file dalam direktori berdasarkan ekstensi tertentu.
#Kondisi: Saat Anda hanya perlu memproses file tertentu berdasarkan tipe file.