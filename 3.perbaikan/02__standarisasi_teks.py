
import pandas as pd
from pathlib import Path

# Menentukan lokasi folder perbaikan
FOLDER = Path(__file__).resolve().parent

# Menentukan lokasi folder hasil
HASIL = FOLDER / "hasil"

# Membuat folder hasil jika belum tersedia
HASIL.mkdir(parents=True, exist_ok=True)

# Membaca data setelah penanganan missing value
df = pd.read_csv(HASIL / "01_hapus_duplikat.csv")

print("===== STANDARISASI TEKS =====")

# Mengidentifikasi kolom yang bertipe teks
kolom_teks = df.select_dtypes(include=["object"]).columns

# Melakukan standarisasi pada setiap kolom teks
for kolom in kolom_teks:

    # Menghapus spasi di awal dan akhir teks
    df[kolom] = df[kolom].str.strip()

    # Menyeragamkan huruf menjadi format Title Case
    df[kolom] = df[kolom].str.title()

# Menampilkan hasil standarisasi
for kolom in kolom_teks:
    print("\nKolom:", kolom)
    print(df[kolom].unique())

# Menyimpan hasil standarisasi teks
df.to_csv(
    HASIL / "02_standarisasi_teks.csv",
    index=False
)

print("\nData berhasil disimpan.")
