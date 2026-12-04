
import pandas as pd
from pathlib import Path

# Menentukan lokasi folder perbaikan
FOLDER = Path(__file__).resolve().parent

# Menentukan lokasi folder hasil
HASIL = FOLDER / "hasil"

# Membuat folder hasil jika belum tersedia
HASIL.mkdir(parents=True, exist_ok=True)

# Membaca data setelah standarisasi teks
df = pd.read_csv(HASIL / "02_standarisasi_teks.csv")

print("===== PENGHAPUSAN KOLOM =====")

# Menampilkan kolom sebelum penghapusan
print("Kolom sebelum penghapusan:")
print(df.columns.tolist())

# Mengidentifikasi kolom indeks tambahan
kolom_hapus = [
    kolom for kolom in df.columns
    if kolom.startswith("Unnamed:")
]

# Menghapus kolom indeks tambahan
df = df.drop(columns=kolom_hapus)

# Menampilkan kolom setelah penghapusan
print("\nKolom setelah penghapusan:")
print(df.columns.tolist())

# Menampilkan ukuran data
print("\nUkuran data:", df.shape)

# Menyimpan hasil penghapusan kolom
df.to_csv(
    HASIL / "03_hapus_kolom.csv",
    index=False
)

print("\nData berhasil disimpan.")
