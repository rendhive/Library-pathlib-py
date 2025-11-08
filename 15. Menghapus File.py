from pathlib import Path

# Menghapus file
file_path = Path('file_baru.txt')
file_path.unlink()  # Menghapus file
print(f"File '{file_path}' telah dihapus.")

#Fungsi: Menghapus file yang ditentukan.
#Kondisi: Ketika Anda telah selesai menggunakan file dan ingin membersihkan filesystem.