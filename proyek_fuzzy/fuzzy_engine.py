"""Mesin Fuzzy Mamdani tiga kategori untuk seleksi mahasiswa baru."""

import numpy as np

AMBANG_KELULUSAN = 60
LABEL_INPUT = ("Rendah", "Sedang", "Tinggi")
LABEL_OUTPUT = ("Rendah", "Sedang", "Tinggi")

MF_RAPOR = {
    "Rendah": (0, 0, 45, 55),
    "Sedang": (45, 55, 70, 80),
    "Tinggi": (70, 80, 100, 100),
}

MF_TES_TULIS = {
    "Rendah": (0, 0, 45, 55),
    "Sedang": (45, 55, 70, 80),
    "Tinggi": (70, 80, 100, 100),
}

MF_OUTPUT = {
    "Rendah": (0, 0, 0, 50),
    "Sedang": (0, 50, 50, 100),
    "Tinggi": (50, 100, 100, 100),
}

RULE_BASE = [
    ("Rendah", "Rendah", "Rendah"),
    ("Rendah", "Sedang", "Sedang"),
    ("Rendah", "Tinggi", "Sedang"),
    ("Sedang", "Rendah", "Sedang"),
    ("Sedang", "Sedang", "Sedang"),
    ("Sedang", "Tinggi", "Tinggi"),
    ("Tinggi", "Rendah", "Sedang"),
    ("Tinggi", "Sedang", "Tinggi"),
    ("Tinggi", "Tinggi", "Tinggi"),
]


def trapesium(x, parameter):
    """Menghitung derajat keanggotaan trapesium untuk skalar/array."""
    a, b, c, d = parameter
    nilai = np.asarray(x, dtype=float)

    if a == b:
        naik = np.where(nilai >= b, 1.0, 0.0)
    else:
        naik = np.clip((nilai - a) / (b - a), 0.0, 1.0)

    if c == d:
        turun = np.where(nilai <= c, 1.0, 0.0)
    else:
        turun = np.clip((d - nilai) / (d - c), 0.0, 1.0)

    hasil = np.minimum(naik, turun)
    return float(hasil) if hasil.ndim == 0 else hasil


def fuzzifikasi(nilai, fungsi_keanggotaan):
    return {
        label: float(trapesium(nilai, parameter))
        for label, parameter in fungsi_keanggotaan.items()
    }


def proses_fuzzy(rapor, tes_tulis):
    """Jalankan fuzzifikasi, inferensi MIN-MAX, dan centroid."""
    rapor = float(rapor)
    tes_tulis = float(tes_tulis)

    if not 0 <= rapor <= 100:
        raise ValueError("Nilai rapor harus antara 0 sampai 100.")
    if not 0 <= tes_tulis <= 100:
        raise ValueError("Nilai tes tulis harus antara 0 sampai 100.")

    fuzzy_rapor = fuzzifikasi(rapor, MF_RAPOR)
    fuzzy_tes = fuzzifikasi(tes_tulis, MF_TES_TULIS)
    hasil_fuzzifikasi = {"rapor": fuzzy_rapor, "tes_tulis": fuzzy_tes}

    domain = np.arange(0, 101, 1)
    agregasi = np.zeros(len(domain), dtype=float)
    daftar_aturan = []
    daftar_implikasi = []

    for nomor, (label_rapor, label_tes, label_output) in enumerate(RULE_BASE, start=1):
        mu_rapor = fuzzy_rapor[label_rapor]
        mu_tes = fuzzy_tes[label_tes]
        alpha = min(mu_rapor, mu_tes)

        mf_output = trapesium(domain, MF_OUTPUT[label_output])
        implikasi = np.minimum(alpha, mf_output)
        agregasi = np.maximum(agregasi, implikasi)

        daftar_aturan.append({
            "aturan": f"R{nomor}",
            "rapor": label_rapor,
            "tes_tulis": label_tes,
            "output": label_output,
            "mu_rapor": mu_rapor,
            "mu_tes": mu_tes,
            "alpha": alpha,
        })
        daftar_implikasi.append({
            "aturan": f"R{nomor}",
            "output": label_output,
            "alpha": alpha,
        })

    penyebut = float(np.sum(agregasi))
    nilai_akhir = 0.0 if penyebut == 0 else float(np.sum(domain * agregasi) / penyebut)
    keputusan = "DITERIMA" if nilai_akhir >= AMBANG_KELULUSAN else "TIDAK DITERIMA"

    return {
        "rapor": rapor,
        "tes_tulis": tes_tulis,
        "nilai_akhir": nilai_akhir,
        "keputusan": keputusan,
        "fuzzifikasi": hasil_fuzzifikasi,
        "aturan": daftar_aturan,
        "inferensi": {
            "domain": domain,
            "agregasi": agregasi,
            "implikasi": daftar_implikasi,
        },
    }
