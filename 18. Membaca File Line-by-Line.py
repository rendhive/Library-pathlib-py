from pathlib import Path

# Membaca file line-by-line
file_path = Path('file_example.txt')
with file_path.open() as file:
    for line in file:
        print(line.strip())
        
#Fungsi: Membaca dan mencetak setiap baris dari file.
#Kondisi: Ketika Anda ingin memproses atau menganalisis konten file baris demi baris.