from pathlib import Path

# Membaca isi file
file_path = Path('file_example.txt')
content = file_path.read_text()
print("Isi file:", content)

#Fungsi: Membaca konten dari file teks.
#Kondisi: Ketika Anda perlu membaca data dari file untuk diproses lebih lanjut.