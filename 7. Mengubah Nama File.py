from pathlib import Path

# Mengubah nama file
old_file = Path('file_tulis.txt')
new_file = Path('file_baru.txt')
old_file.rename(new_file)
print(f"File '{old_file}' telah diganti namanya menjadi '{new_file}'.")

#Fungsi: Mengganti nama file yang ada.
#Kondisi: Ketika Anda ingin memperbaiki nama file atau mengatur ulang penamaannya menjadi lebih bermakna.
