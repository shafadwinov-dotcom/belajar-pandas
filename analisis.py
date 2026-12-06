
# 1. PERSIAPAN DATA
import pandas as pd
from pathlib import Path

FOLDER_HASIL = Path("hasil_analisis") 
FOLDER_HASIL.mkdir(exist_ok=True)


def simpan(tabel, nama_file, index=False):
    """Simpan tabel hasil ke folder hasil_analisis (format .csv)."""
    tabel.to_csv(FOLDER_HASIL / nama_file, index=index, encoding="utf-8-sig")
    print(f"  tersimpan: {nama_file}")


df = pd.read_csv(
    Path("4.data bersih") / "onlinefoods_bersih.csv",
    sep=","
)
print(df.shape)
print(df.dtypes)

# 2. PEMETAAN KOLOM

pemetaan = pd.DataFrame(
    [
        ("Waktu", "(tidak ada)", "tren tidak dapat dihitung"),
        ("Angka", "Age, Family size", "dirata-ratakan"),
        (
            "Ordinal (rentang)",
            "Monthly Income",
            "dikelompokkan dan diurutkan; tidak dijumlah/dirata-ratakan "
            "karena nilai aslinya tidak tersedia",
        ),
        (
            "Kategori",
            "Gender, Marital Status, Occupation, Educational Qualifications",
            "pengelompokan",
        ),
        (
            "Wilayah",
            "Pin code",
            "identitas wilayah (bukan individu); dipakai untuk peringkat wilayah",
        ),
        (
            "Identitas buatan",
            "id_observasi (dari nomor baris)",
            "menghitung banyaknya observasi; bukan bukti individu unik",
        ),
        ("Hasil", "Output, Feedback", "diubah menjadi 0/1 untuk dihitung rasionya"),
    ],
    columns=["peran_kolom", "kolom_di_data", "dipakai_untuk"],
)
simpan(pemetaan, "00_pemetaan_kolom.csv")


# 3. KOLOM TURUNAN

# ID buatan dari nomor baris: penanda observasi, bukan ID responden asli
df["id_observasi"] = range(1, len(df) + 1)

# Kolom 0/1 agar rasio dapat dihitung dengan sum()
df["pesan_ulang"] = (df["Output"] == "Yes").astype(int)
df["feedback_positif"] = (df["Feedback"] == "Positive").astype(int)

# Kelompok usia (pengganti kolom periode)
df["kelompok_usia"] = pd.cut(
    df["Age"],
    bins=[17, 21, 24, 27, 30, 40],
    labels=["18-21", "22-24", "25-27", "28-30", "31+"],
)

# Monthly Income bersifat ordinal: tetapkan urutan tingkatnya
urutan_pendapatan = [
    "No Income",
    "Below Rs.10000",
    "10001 To 25000",
    "25001 To 50000",
    "More Than 50000",
]
df["Monthly Income"] = pd.Categorical(
    df["Monthly Income"], categories=urutan_pendapatan, ordered=True
)

# Pemeriksaan duplikat
kolom_asli = [c for c in df.columns
              if c not in ("id_observasi", "pesan_ulang", "feedback_positif",
                           "kelompok_usia")]
n_duplikat_penuh = int(df.duplicated(subset=kolom_asli).sum())
# Profil demografis sama (tanpa lokasi): indikasi lemah saja
kolom_profil = [c for c in kolom_asli
                if c not in ("latitude", "longitude", "Pin code")]
n_duplikat_profil = int(df.duplicated(subset=kolom_profil).sum())
print(f"Baris duplikat penuh     : {n_duplikat_penuh}")
print(f"Baris dengan profil sama : {n_duplikat_profil} "
      "(indikasi lemah, belum tentu orang yang sama)")

# 4. PERHITUNGAN KPI  (empat pola: total, jumlah unik, rasio, rata-rata)

total_a = df["pesan_ulang"].sum()  # total pesan ulang
total_b = df["feedback_positif"].sum()  # total feedback positif
jumlah = df["id_observasi"].nunique()  # jumlah observasi (baris survei)

rasio_pesan_ulang = total_a / jumlah
rasio_positif = total_b / jumlah
rata_usia = df["Age"].sum() / jumlah
rata_keluarga = df["Family size"].sum() / jumlah

# Rasio bersyarat: pesan ulang pada feedback positif vs negatif
pesan_ulang_puas = (
    df.loc[df["feedback_positif"] == 1, "pesan_ulang"].sum()
    / df["feedback_positif"].sum()
)
pesan_ulang_tak_puas = (
    df.loc[df["feedback_positif"] == 0, "pesan_ulang"].sum()
    / (df["feedback_positif"] == 0).sum()
)

print(f"Jumlah observasi        : {jumlah:,}")
print(f"Total pesan ulang       : {total_a:,.0f}")
print(f"Tingkat pesan ulang     : {rasio_pesan_ulang:.1%}")
print(f"Tingkat feedback positif: {rasio_positif:.1%}")
print(f"Rata-rata usia          : {rata_usia:,.1f} tahun")
print(f"Rata-rata keluarga      : {rata_keluarga:,.1f} orang")
print(f"Pesan ulang | positif   : {pesan_ulang_puas:.1%}")
print(f"Pesan ulang | negatif   : {pesan_ulang_tak_puas:.1%}")

kpi = pd.DataFrame(
    {
        "kpi": [
            "Jumlah observasi (baris survei)",
            "Tingkat pesan ulang",
            "Tingkat feedback positif",
            "Rata-rata usia (tahun)",
            "Rata-rata ukuran keluarga (orang)",
            "Tingkat pesan ulang pada feedback positif",
            "Tingkat pesan ulang pada feedback negatif",
            "Baris duplikat penuh",
            "Baris dengan profil demografis sama (indikasi lemah)",
        ],
        "nilai": [
            jumlah,
            round(rasio_pesan_ulang, 4),
            round(rasio_positif, 4),
            round(rata_usia, 2),
            round(rata_keluarga, 2),
            round(pesan_ulang_puas, 4),
            round(pesan_ulang_tak_puas, 4),
            n_duplikat_penuh,
            n_duplikat_profil,
        ],
        "satuan": ["baris", "rasio 0-1", "rasio 0-1", "tahun", "orang",
                   "rasio 0-1", "rasio 0-1", "baris", "baris"],
    }
)
simpan(kpi, "01_kpi_utama.csv")


# 5. PENGELOMPOKAN (GROUPING)

kolom_kategori = {
    "Occupation": "pekerjaan",
    "Monthly Income": "pendapatan",
    "Educational Qualifications": "pendidikan",
    "Gender": "jenis_kelamin",
    "Marital Status": "status_pernikahan",
    "kelompok_usia": "kelompok_usia",
}

for kolom, nama in kolom_kategori.items():
    ringkas = df.groupby(kolom, observed=True).agg(
        observasi=("id_observasi", "count"),
        pesan_ulang=("pesan_ulang", "sum"),
        feedback_positif=("feedback_positif", "sum"),
        rata_usia=("Age", "mean"),
        rata_keluarga=("Family size", "mean"),
    )

    if kolom == "Monthly Income":
        # Data ordinal: urut menurut tingkat pendapatan (rendah -> tinggi)
        ringkas = ringkas.sort_index()
    else:
        # Kategori lain: urut dari observasi terbesar (sesuai instruksi)
        ringkas = ringkas.sort_values("observasi", ascending=False)

    ringkas["tingkat_pesan_ulang"] = ringkas["pesan_ulang"] / ringkas["observasi"]
    ringkas["tingkat_positif"] = ringkas["feedback_positif"] / ringkas["observasi"]
    ringkas["porsi_observasi"] = ringkas["observasi"] / jumlah

    simpan(ringkas.round(4).reset_index(), f"02_ringkasan_{nama}.csv")


# 6. ANALISIS TREN & PERINGKAT

# Nilai tertinggi: lima WILAYAH (kode pos) dengan observasi terbanyak
top5_pin = (
    df.groupby("Pin code")["id_observasi"]
    .count()
    .nlargest(5)
    .rename("observasi")
)
simpan(top5_pin.reset_index(), "03_top5_wilayah_kode_pos.csv")

#  Kelompok dengan tingkat pesan ulang tertinggi 
kandidat = []
for kolom, nama in kolom_kategori.items():
    g = df.groupby(kolom, observed=True).agg(
        observasi=("id_observasi", "count"),
        tingkat_pesan_ulang=("pesan_ulang", "mean"),
        tingkat_positif=("feedback_positif", "mean"),
    )
    g = g[g["observasi"] >= 20].reset_index()
    g.insert(0, "dimensi", nama)
    kandidat.append(g.rename(columns={kolom: "kelompok"}))
peringkat = (
    pd.concat(kandidat, ignore_index=True)
    .sort_values("tingkat_pesan_ulang", ascending=False)
    .head(10)
)
simpan(peringkat.round(4), "04_peringkat_pesan_ulang.csv")

# Porsi terbesar: value_counts(normalize=True)
porsi = []
for kolom in ["Occupation", "Feedback", "Output"]:
    p = df[kolom].value_counts(normalize=True).rename("porsi").reset_index()
    p.columns = ["kategori", "porsi"]
    p.insert(0, "dimensi", kolom)
    porsi.append(p)
simpan(pd.concat(porsi, ignore_index=True).round(4), "05_porsi_kategori.csv")

# Tabel silang (pivot_table)
silang_jumlah = df.pivot_table(
    index="Occupation",
    columns="Monthly Income",
    values="id_observasi",
    aggfunc="count",
    observed=False,
    fill_value=0,
)
simpan(silang_jumlah, "06_silang_pekerjaan_x_pendapatan_jumlah.csv", index=True)

silang_rasio = df.pivot_table(
    index="Occupation",
    columns="Monthly Income",
    values="pesan_ulang",
    aggfunc="mean",
    observed=False,
).round(4)
simpan(silang_rasio, "07_silang_pekerjaan_x_pendapatan_pesan_ulang.csv", index=True)

silang_didik = df.pivot_table(
    index="Educational Qualifications",
    columns="Feedback",
    values="id_observasi",
    aggfunc="count",
    fill_value=0,
)
simpan(silang_didik, "08_silang_pendidikan_x_feedback.csv", index=True)

print("\nSelesai. Seluruh hasil ada di folder:", FOLDER_HASIL.resolve())