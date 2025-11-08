from pathlib import Path

# Membuat path baru
new_dir = Path('folder_baru')
new_dir.mkdir(exist_ok=True)  # Membuat direktori jika belum ada
print(f"Direktori '{new_dir}' telah dibuat.")


#Fungsi: Membuat direktori baru jika belum ada.
#Kondisi: Ketika Anda perlu menyiapkan struktur folder untuk menyimpan file.