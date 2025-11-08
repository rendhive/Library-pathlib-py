from pathlib import Path
import shutil

# Menyalin file
src_file = Path('file_baru.txt')
dst_file = Path('file_salinan.txt')
shutil.copy(src_file, dst_file)
print(f"File '{src_file}' telah disalin menjadi '{dst_file}'.")


#Fungsi: Menyalin file dari satu lokasi ke lokasi lain.
#Kondisi: Ketika Anda perlu membuat cadangan file atau menduplikasi file.