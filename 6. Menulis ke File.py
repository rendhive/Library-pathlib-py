from pathlib import Path

# Menulis ke file
file_path = Path('file_tulis.txt')
file_path.write_text("Ini adalah teks yang ditulis ke dalam file.")
print("Teks telah ditulis ke file.")

#Fungsi: Menulis teks ke dalam file.
#Kondisi: Ketika Anda perlu menyimpan data atau hasil output ke file untuk pemrosesan lebih lanjut.