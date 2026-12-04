
import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama dan folder perbaikan
FOLDER = Path(__file__).resolve().parent
ROOT = FOLDER.parent

# Menentukan lokasi folder hasil
HASIL = FOLDER / "hasil"

# Membuat folder hasil jika belum tersedia
HASIL.mkdir(parents=True, exist_ok=True)

# Membaca data setelah penghapusan kolom
df = pd.read_csv(HASIL / "03_hapus_kolom.csv")

print("===== VALIDASI DATA =====")

# Memeriksa ukuran dataset
print("Ukuran data:", df.shape)

# Memeriksa missing value
print("\nJumlah missing value:")
print(df.isnull().sum())

# Memeriksa data duplikat
print("\nJumlah data duplikat:")
print(df.duplicated().sum())

# Memeriksa tipe data
print("\nTipe data:")
print(df.dtypes)

# Menyimpan hasil validasi
df.to_csv(
    HASIL / "04_validasi_data.csv",
    index=False
)

# Menghitung jumlah missing value dan duplikat
missing = df.isnull().sum().sum()
duplikat = df.duplicated().sum()

# Memeriksa apakah dataset sudah bersih
if missing == 0 and duplikat == 0:

    # Menentukan lokasi folder data bersih
    folder_bersih = ROOT / "4.data bersih"

    # Membuat folder data bersih jika belum tersedia
    folder_bersih.mkdir(parents=True, exist_ok=True)

    # Menyimpan dataset final
    df.to_csv(
        folder_bersih / "onlinefoods_bersih.csv",
        index=False
    )

    print("\n===== VALIDASI BERHASIL =====")
    print("Data sudah bersih.")
    print("Dataset final berhasil disimpan.")

else:
    print("\n===== VALIDASI GAGAL =====")
    print("Data masih memiliki missing value atau duplikat.")
    print("Silakan periksa kembali tahapan preprocessing.")
