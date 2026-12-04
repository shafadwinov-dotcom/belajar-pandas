
import pandas as pd
from pathlib import Path

# Menentukan lokasi folder perbaikan
FOLDER = Path(__file__).resolve().parent

# Menentukan lokasi folder hasil
HASIL = FOLDER / "hasil"

# Membuat folder hasil jika belum tersedia
HASIL.mkdir(parents=True, exist_ok=True)

# Membaca data awal
df = pd.read_csv(HASIL / "data_awal.csv")

print("===== PENGHAPUSAN DUPLIKAT =====")

# Memeriksa jumlah duplikat sebelum dihapus
print("Duplikat sebelum dihapus:", df.duplicated().sum())

# Menghapus data duplikat
df = df.drop_duplicates()

# Memeriksa jumlah duplikat setelah dihapus
print("Duplikat setelah dihapus:", df.duplicated().sum())

# Menampilkan ukuran data setelah penghapusan
print("Ukuran data:", df.shape)

# Menyimpan hasil penghapusan duplikat
df.to_csv(
    HASIL / "01_hapus_duplikat.csv",
    index=False
)

print("\nData berhasil disimpan.")
