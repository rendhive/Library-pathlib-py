from pathlib import Path

# Memeriksa eksistensi file
file_path = Path('file_example.txt')
if file_path.exists():
    print(f"File '{file_path}' ada.")
else:
    print(f"File '{file_path}' tidak ada.")

#Fungsi: Memeriksa apakah file yang dimaksud ada.
#Kondisi: Ketika Anda ingin melakukan operasi pada file hanya jika file tersebut ada.
