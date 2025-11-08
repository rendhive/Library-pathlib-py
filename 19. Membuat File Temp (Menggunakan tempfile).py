from pathlib import Path
import tempfile

# Membuat file sementara
with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_path = Path(temp_file.name)
    temp_file.write(b"Isi file sementara.")
    print(f"File sementara telah dibuat: {temp_path}")

#Fungsi: Membuat file sementara dan menuliskan informasi ke dalamnya.
#Kondisi: Ketika Anda memerlukan file sementara untuk operasi sementara atau pengujian.