
import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama belajar-pandas
ROOT = Path(__file__).resolve().parent.parent

# Menentukan lokasi dataset mentah
file_data = ROOT / "1.data mentah" / "onlinefoods.csv"

# Membaca dataset mentah
df = pd.read_csv(file_data)

# Menampilkan ukuran dataset
print("===== IDENTIFIKASI DATA =====")
print("Ukuran data:", df.shape)

# Menampilkan informasi dataset
print("\n===== INFORMASI DATA =====")
df.info()

# Memeriksa missing value
print("\n===== MISSING VALUE =====")
print(df.isnull().sum())

# Memeriksa data duplikat
print("\n===== DUPLICATE =====")
print("Jumlah duplikat:", df.duplicated().sum())

# Menentukan lokasi folder hasil preprocessing
folder_hasil = ROOT / "3.perbaikan" / "hasil"

# Membuat folder hasil jika belum tersedia
folder_hasil.mkdir(parents=True, exist_ok=True)

# Menyimpan data awal
df.to_csv(
    folder_hasil / "data_awal.csv",
    index=False
)

print("\nData awal berhasil disimpan.")
print("Lokasi penyimpanan:", folder_hasil / "data_awal.csv")
