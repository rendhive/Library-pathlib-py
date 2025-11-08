from pathlib import Path

# Menghapus direktori
folder_to_delete = Path('folder_baru')
folder_to_delete.rmdir()  # Hanya dapat menghapus direktori yang kosong
print(f"Direktori '{folder_to_delete}' telah dihapus.")


#Fungsi: Menghapus direktori yang kosong.
#Kondisi: Ketika Anda telah menyelesaikan pekerjaan dalam direktori dan ingin membersihkannya.
