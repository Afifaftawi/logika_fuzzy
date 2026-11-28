
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from fuzzy_engine import proses_fuzzy


# ==========================================================
# 1. MENENTUKAN LOKASI FILE
# ==========================================================

folder = Path(__file__).resolve().parent

file_dataset = folder / "data" / "test_cases.csv"

file_grafik = folder / "evaluasi_prediksi_vs_aktual.png"

file_hasil = folder / "hasil_evaluasi.csv"


# ==========================================================
# 2. MEMBACA DAN MEMVALIDASI DATASET
# ==========================================================

df = pd.read_csv(file_dataset)

kolom_wajib = [
    "id",
    "nama_pelamar",
    "nilai_rapor",
    "nilai_tes_tulis",
    "nilai_akhir_acuan",
    "keputusan_acuan",
    "skenario"
]

for kolom in kolom_wajib:
    if kolom not in df.columns:
        raise ValueError(f"Kolom {kolom} tidak ditemukan dalam dataset.")

kolom_numerik = [
    "nilai_rapor",
    "nilai_tes_tulis",
    "nilai_akhir_acuan"
]

for kolom in kolom_numerik:
    df[kolom] = pd.to_numeric(df[kolom], errors="raise")

if df[kolom_numerik].isna().any().any():
    raise ValueError("Dataset memiliki nilai numerik kosong.")

if not df[kolom_numerik].map(np.isfinite).all().all():
    raise ValueError("Dataset memiliki nilai numerik tidak valid.")

if not df["nilai_rapor"].between(0, 100).all():
    raise ValueError("Nilai rapor harus berada pada rentang 0-100.")

if not df["nilai_tes_tulis"].between(0, 100).all():
    raise ValueError("Nilai tes tulis harus berada pada rentang 0-100.")

if not df["nilai_akhir_acuan"].between(0, 100).all():
    raise ValueError("Nilai akhir acuan harus berada pada rentang 0-100.")

if len(df) == 0:
    raise ValueError("Dataset kosong.")

print("=" * 75)
print("DATA PENGUJIAN SELEKSI PENERIMAAN MAHASISWA BARU")
print("=" * 75)

print(df.head())

print("\nTotal data pengujian:", len(df))


# ==========================================================
# 3. EKSEKUSI BATCH TESTING SISTEM FUZZY MAMDANI
# ==========================================================

prediksi_fuzzy = []
keputusan_fuzzy = []

for index, row in df.iterrows():

    # Mengambil nilai input dari dataset
    nilai_rapor = row["nilai_rapor"]

    nilai_tes = row["nilai_tes_tulis"]

    # Menjalankan sistem fuzzy Mamdani
    hasil = proses_fuzzy(
        nilai_rapor,
        nilai_tes
    )

    # Menyimpan nilai akhir hasil defuzzifikasi
    prediksi_fuzzy.append(
        hasil["nilai_akhir"]
    )

    # Menyimpan keputusan penerimaan
    keputusan_fuzzy.append(
        hasil["keputusan"]
    )


# Menambahkan hasil prediksi ke DataFrame
df["prediksi_fuzzy"] = prediksi_fuzzy

df["keputusan_fuzzy"] = keputusan_fuzzy


# ==========================================================
# 4. MENGHITUNG ERROR PREDIKSI
# ==========================================================

df["error_absolut"] = np.abs(
    df["nilai_akhir_acuan"] - df["prediksi_fuzzy"]
)

df["error_kuadrat"] = (
    df["nilai_akhir_acuan"] - df["prediksi_fuzzy"]
) ** 2


# ==========================================================
# 5. PERHITUNGAN METRIK EVALUASI (MAE DAN RMSE)
# ==========================================================

mae = df["error_absolut"].mean()

rmse = np.sqrt(
    df["error_kuadrat"].mean()
)


# ==========================================================
# 6. EVALUASI KEPUTUSAN PENERIMAAN
# ==========================================================

df["keputusan_acuan"] = (
    df["keputusan_acuan"]
    .astype(str)
    .str.strip()
    .str.upper()
)

df["keputusan_fuzzy"] = (
    df["keputusan_fuzzy"]
    .astype(str)
    .str.strip()
    .str.upper()
)

df["kesesuaian_keputusan"] = (
    df["keputusan_acuan"] == df["keputusan_fuzzy"]
)

jumlah_cocok = df["kesesuaian_keputusan"].sum()

jumlah_tidak_cocok = len(df) - jumlah_cocok

akurasi_keputusan = (
    jumlah_cocok / len(df)
) * 100


# ==========================================================
# 7. MENAMPILKAN HASIL PENGUJIAN
# ==========================================================

print("\n" + "=" * 110)

print("HASIL PENGUJIAN SISTEM FUZZY MAMDANI")

print("=" * 110)

kolom_hasil = [
    "id",
    "nama_pelamar",
    "nilai_rapor",
    "nilai_tes_tulis",
    "nilai_akhir_acuan",
    "prediksi_fuzzy",
    "error_absolut",
    "keputusan_acuan",
    "keputusan_fuzzy"
]

print(
    df[kolom_hasil].to_string(
        index=False,
        formatters={
            "nilai_akhir_acuan": "{:.2f}".format,
            "prediksi_fuzzy": "{:.2f}".format,
            "error_absolut": "{:.2f}".format
        }
    )
)


# ==========================================================
# 8. MENAMPILKAN METRIK EVALUASI
# ==========================================================

print("\n" + "=" * 75)

print("HASIL PENGUKURAN KINERJA SISTEM FUZZY")

print("=" * 75)

print(f"Total Sampel Uji (N)       : {len(df)}")

print(f"Mean Absolute Error (MAE)  : {mae:.3f} poin")

print(f"Root Mean Squared Error    : {rmse:.3f} poin")

print(f"Keputusan Sesuai           : {jumlah_cocok}")

print(f"Keputusan Tidak Sesuai     : {jumlah_tidak_cocok}")

print(f"Akurasi Keputusan          : {akurasi_keputusan:.2f}%")

print("=" * 75)


# ==========================================================
# 9. MENYIMPAN HASIL EVALUASI KE CSV
# ==========================================================

df.to_csv(
    file_hasil,
    index=False,
    encoding="utf-8-sig"
)

print("\nHasil evaluasi berhasil disimpan:")
print(file_hasil)


# ==========================================================
# 10. VISUALISASI PERBANDINGAN AKTUAL VS PREDIKSI
# ==========================================================

plt.figure(figsize=(12, 6))

x_idx = np.arange(1, len(df) + 1)

plt.plot(
    x_idx,
    df["nilai_akhir_acuan"],
    "ro-",
    label="Nilai Akhir Acuan (Dataset)",
    linewidth=2,
    markersize=5
)

plt.plot(
    x_idx,
    df["prediksi_fuzzy"],
    "bs--",
    label="Output Sistem Fuzzy Mamdani",
    linewidth=2,
    markersize=5
)

plt.title(
    f"Evaluasi Sistem Fuzzy Mamdani: "
    f"Acuan vs Prediksi (MAE: {mae:.2f})",
    fontsize=13,
    fontweight="bold"
)

plt.xlabel(
    "Nomor Pelamar",
    fontsize=11
)

plt.ylabel(
    "Nilai Akhir",
    fontsize=11
)

plt.xticks(x_idx)

plt.ylim(0, 105)

plt.grid(
    True,
    linestyle=":",
    alpha=0.6
)

plt.legend(
    loc="upper left",
    fontsize=10
)

plt.tight_layout()

plt.savefig(
    file_grafik,
    dpi=300
)

plt.show()


# ==========================================================
# 11. INFORMASI FILE HASIL
# ==========================================================

print("\nGrafik evaluasi berhasil disimpan:")
print(file_grafik)

print("\nPROSES EVALUASI SELESAI.")
