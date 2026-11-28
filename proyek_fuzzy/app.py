"""Aplikasi Streamlit Seleksi Penerimaan Mahasiswa Baru dengan Fuzzy Mamdani."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

import fuzzy_engine as fe


# =============================================================
# 1. KONFIGURASI APLIKASI DAN TAMPILAN
# =============================================================

st.set_page_config(
    page_title="SIPENA",
    page_icon="🎓",
    layout="wide"

)

BASE_DIR = Path(__file__).resolve().parent
FILE_DATASET = BASE_DIR / "data" / "test_cases.csv"

st.markdown(
    """
    <style>
    :root {
        --navy: #102235;
        --navy-soft: #172d42;
        --navy-light: #213d55;
        --teal: #248f91;
        --teal-light: #dff1ef;
        --gold: #c6a66b;
        --surface: #ffffff;
        --page: #f3f6fa;
        --ink: #1c2b3a;
        --muted: #748294;
        --line: #e3e9f0;
    }

    html, body, [class*="css"] {
        font-family: Inter, "Segoe UI", sans-serif;
    }

    .stApp {
        background: linear-gradient(180deg, #f5f7fb 0%, #eef2f7 100%);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(243, 246, 250, 0.88);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #102235 0%, #142b40 58%, #18364c 100%);
        border-right: 1px solid #294258;
    }

    [data-testid="stSidebar"] * {
        color: #edf3f8;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #b9c8d5;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] > div {
        gap: 5px;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding: 10px 12px;
        border: 1px solid transparent;
        border-radius: 10px;
        transition: background 160ms ease, border-color 160ms ease;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(255, 255, 255, 0.08);
        border-color: rgba(255, 255, 255, 0.08);
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
        background: rgba(45, 151, 151, 0.20);
        border-color: rgba(88, 190, 184, 0.30);
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label p {
        color: #edf3f8;
        font-weight: 600;
    }

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 1460px;
    }

    .brand-lockup {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 8px 2px 16px 2px;
    }

    .brand-mark {
        width: 42px;
        height: 42px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 12px;
        color: #ffffff;
        font-size: 1.35rem;
        font-weight: 800;
        background: linear-gradient(145deg, #2b9b9a, #176b78);
        border: 1px solid rgba(255,255,255,0.18);
        box-shadow: 0 7px 18px rgba(0,0,0,0.18);
    }

    .brand-name {
        color: #ffffff;
        font-size: 1.25rem;
        font-weight: 800;
        letter-spacing: 0.10em;
        line-height: 1.15;
    }

    .brand-subtitle {
        color: #aec0ce;
        font-size: 0.68rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-top: 4px;
    }

    .sidebar-caption {
        color: #aebfcd !important;
        font-size: 0.78rem;
        line-height: 1.55;
    }

    .hero {
        position: relative;
        overflow: hidden;
        background: linear-gradient(118deg, #102235 0%, #17344b 58%, #1d5260 100%);
        color: white;
        padding: 28px 32px 29px 32px;
        border: 1px solid rgba(255,255,255,0.10);
        border-radius: 18px;
        margin-bottom: 22px;
        box-shadow: 0 12px 30px rgba(16, 34, 53, 0.14);
    }

    .hero:before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 76px;
        height: 4px;
        background: var(--gold);
        border-radius: 0 0 5px 0;
    }

    .hero:after {
        content: "";
        position: absolute;
        width: 230px;
        height: 230px;
        right: -82px;
        top: -112px;
        border: 1px solid rgba(255,255,255,0.10);
        border-radius: 50%;
        box-shadow: 0 0 0 22px rgba(255,255,255,0.025), 0 0 0 48px rgba(255,255,255,0.02);
        pointer-events: none;
    }

    .hero-kicker {
        color: #d7c49d;
        font-size: 0.69rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        font-weight: 750;
        margin-bottom: 9px;
    }

    .hero h1 {
        position: relative;
        z-index: 1;
        color: #ffffff;
        font-size: 1.9rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        margin: 0 0 8px 0;
    }

    .hero p {
        position: relative;
        z-index: 1;
        color: #d6e2e9;
        margin: 0;
        font-size: 0.96rem;
        line-height: 1.55;
        max-width: 850px;
    }

    .metric-card {
        position: relative;
        overflow: hidden;
        background: #ffffff;
        border: 1px solid var(--line);
        border-radius: 15px;
        padding: 19px 20px;
        min-height: 112px;
        box-shadow: 0 5px 18px rgba(25, 42, 62, 0.055);
        transition: transform 160ms ease, box-shadow 160ms ease;
    }

    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 9px 22px rgba(25, 42, 62, 0.09);
    }

    .metric-card:before {
        content: "";
        position: absolute;
        left: 0;
        top: 0;
        bottom: 0;
        width: 4px;
        background: linear-gradient(180deg, var(--teal), #78b8b3);
    }

    .metric-label {
        color: var(--muted);
        font-size: 0.80rem;
        font-weight: 600;
        margin-bottom: 9px;
    }

    .metric-value {
        color: var(--navy);
        font-size: 1.65rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        line-height: 1.2;
    }

    .section-title {
        color: var(--navy);
        font-size: 1.04rem;
        font-weight: 750;
        letter-spacing: -0.01em;
        margin: 9px 0 13px 0;
    }

    .info-note {
        background: #eaf2f4;
        border: 1px solid #d8e6e9;
        border-left: 4px solid var(--teal);
        border-radius: 10px;
        padding: 13px 16px;
        color: #38515d;
        font-size: 0.88rem;
        line-height: 1.55;
        margin: 12px 0 18px 0;
    }

    div[data-testid="stDataFrame"] {
        background: #ffffff;
        border: 1px solid var(--line);
        border-radius: 12px;
        overflow: hidden;
    }

    [data-testid="stExpander"] {
        background: rgba(255,255,255,0.82);
        border: 1px solid var(--line);
        border-radius: 13px;
    }

    [data-testid="stExpander"] summary {
        color: var(--navy);
        font-weight: 700;
    }

    .stTextInput input, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
        border-radius: 10px;
    }

    .stButton > button, .stDownloadButton > button {
        border-radius: 10px;
        font-weight: 700;
        min-height: 43px;
        transition: transform 140ms ease, box-shadow 140ms ease;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(110deg, #17344b, #1b5964);
        border: 1px solid #1b5964;
        color: #ffffff;
        box-shadow: 0 5px 13px rgba(21, 67, 82, 0.15);
    }

    .stButton > button:hover, .stDownloadButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 7px 16px rgba(16, 34, 53, 0.12);
    }

    [data-testid="stAlert"] {
        border-radius: 11px;
    }

    hr {
        border-color: #dfe6ed;
    }

    @media (max-width: 700px) {
        .block-container {
            padding-top: 1rem;
            padding-bottom: 2rem;
        }
        .hero {
            padding: 23px 21px;
        }
        .hero h1 {
            font-size: 1.55rem;
        }
        .metric-card {
            min-height: 98px;
            padding: 15px 16px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =============================================================
# 2. FUNGSI BANTUAN DAN PENGOLAHAN DATASET
# =============================================================


def format_angka(nilai, desimal=2):
    """Format angka bergaya Indonesia, contoh 1.234,56."""
    teks = f"{float(nilai):,.{desimal}f}"
    return teks.replace(",", "X").replace(".", ",").replace("X", ".")


def buat_kartu(label, nilai):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{nilai}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def baca_dataset(lokasi_file):
    data = pd.read_csv(lokasi_file)
    kolom_wajib = {
        "id",
        "nama_pelamar",
        "nilai_rapor",
        "nilai_tes_tulis",
        "nilai_akhir_acuan",
        "keputusan_acuan",
    }
    kolom_hilang = kolom_wajib.difference(data.columns)
    if kolom_hilang:
        raise ValueError(
            "Kolom dataset belum lengkap: " + ", ".join(sorted(kolom_hilang))
        )
    return data


def evaluasi_dataset(data):
    """Jalankan mesin fuzzy untuk setiap baris dataset."""
    hasil_baris = []

    for _, baris in data.iterrows():
        rapor = float(baris["nilai_rapor"])
        tes = float(baris["nilai_tes_tulis"])
        hasil = fe.proses_fuzzy(rapor, tes)
        nilai_prediksi = float(hasil["nilai_akhir"])

        keputusan_prediksi = (
            "DITERIMA"
            if nilai_prediksi >= fe.AMBANG_KELULUSAN
            else "TIDAK DITERIMA"
        )

        hasil_baris.append(
            {
                "nilai_akhir_prediksi": nilai_prediksi,
                "keputusan_prediksi": keputusan_prediksi,
            }
        )

    hasil_df = pd.concat(
        [data.reset_index(drop=True), pd.DataFrame(hasil_baris)], axis=1
    )
    hasil_df["keputusan_acuan"] = (
        hasil_df["keputusan_acuan"].astype(str).str.strip().str.upper()
    )
    hasil_df["selisih"] = (
        hasil_df["nilai_akhir_prediksi"]
        - pd.to_numeric(hasil_df["nilai_akhir_acuan"], errors="coerce")
    )
    hasil_df["error_absolut"] = hasil_df["selisih"].abs()
    return hasil_df


def kategori_output(nilai):
    """Ambil label output dengan derajat keanggotaan terbesar."""
    derajat = {
        label: float(fe.trapesium(nilai, parameter))
        for label, parameter in fe.MF_OUTPUT.items()
    }
    return max(derajat, key=derajat.get)


def tampilkan_header(judul, deskripsi):
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-kicker">Sistem Informasi Seleksi Mahasiswa Baru</div>
            <h1>{judul}</h1>
            <p>{deskripsi}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# =============================================================
# 3. MEMUAT DATASET DAN MENGHITUNG HASIL EVALUASI
# =============================================================

try:
    dataset = baca_dataset(str(FILE_DATASET))
    hasil_dataset = evaluasi_dataset(dataset)
    data_tersedia = True
    pesan_error_dataset = ""
except Exception as error:
    dataset = pd.DataFrame()
    hasil_dataset = pd.DataFrame()
    data_tersedia = False
    pesan_error_dataset = str(error)

if "riwayat_seleksi" not in st.session_state:
    st.session_state.riwayat_seleksi = []

if "hasil_terakhir" not in st.session_state:
    st.session_state.hasil_terakhir = None


# =============================================================
# 4. SIDEBAR DAN NAVIGASI
# =============================================================

with st.sidebar:
    st.markdown(
        """
        <div class="brand-lockup">
            <div class="brand-mark">S</div>
            <div>
                <div class="brand-name">SIPENA</div>
                <div class="brand-subtitle">Sistem Informasi Seleksi Mahasiswa Baru</div>
            </div>
        </div>
        <p class="sidebar-caption">Sistem Penentuan Nilai Akhir Seleksi Penerimaan Mahasiswa Baru</p>
        """,
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown("**MENU UTAMA**")

    halaman = st.radio(
        "Navigasi",
        [
            "🏠 Dashboard",
            "🧮 Seleksi Mahasiswa",
            "📋 Dataset Pelamar",
            "🕘 Riwayat & Ekspor",
            "ℹ️ Tentang Sistem",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown(
        '<p class="sidebar-caption">Sistem ini merupakan simulasi sebagai bahan tugas kuliah Logika Fuzzy, bukan keputusan penerimaan resmi.</p>',
        unsafe_allow_html=True,
    )


# =============================================================
# 5. HALAMAN DASHBOARD
# =============================================================

if halaman == "🏠 Dashboard":
    tampilkan_header(
        "SIPENA",
        "Sistem Penentuan Nilai Akhir Seleksi Penerimaan Mahasiswa Baru",
    )

    if not data_tersedia:
        st.error(f"Dataset belum dapat dibaca: {pesan_error_dataset}")
        st.info("Pastikan file test_cases.csv berada di folder proyek_fuzzy/data/.")
    else:
        mae = hasil_dataset["error_absolut"].mean()
        rmse = np.sqrt(np.mean(hasil_dataset["selisih"] ** 2))
        rata_rata = pd.to_numeric(
            hasil_dataset["nilai_akhir_acuan"], errors="coerce"
        ).mean()

        kolom_kartu = st.columns(4)
        with kolom_kartu[0]:
            buat_kartu("Jumlah pelamar (dataset)", f"{len(hasil_dataset)}")
        with kolom_kartu[1]:
            buat_kartu("Rata-rata nilai acuan", format_angka(rata_rata))
        with kolom_kartu[2]:
            buat_kartu("MAE", format_angka(mae))
        with kolom_kartu[3]:
            buat_kartu("RMSE", format_angka(rmse))

        st.write("")
        kolom_grafik_1, kolom_grafik_2 = st.columns([1.15, 1])

        with kolom_grafik_1:
            st.markdown('<div class="section-title">Nilai Acuan vs Prediksi Fuzzy</div>', unsafe_allow_html=True)
            fig, ax = plt.subplots(figsize=(7, 4.2))
            fig.patch.set_facecolor("white")
            ax.set_facecolor("#fbfcfc")
            aktual = hasil_dataset["nilai_akhir_acuan"].astype(float)
            prediksi = hasil_dataset["nilai_akhir_prediksi"].astype(float)
            ax.scatter(aktual, prediksi, alpha=0.82, s=48, label="Prediksi fuzzy")
            ax.plot([0, 100], [0, 100], linestyle="--", linewidth=1.6, label="Prediksi = acuan")
            ax.set_xlabel("Nilai akhir acuan")
            ax.set_ylabel("Nilai akhir prediksi fuzzy")
            ax.set_xlim(0, 100)
            ax.set_ylim(0, 100)
            ax.grid(True, alpha=0.22)
            ax.legend(frameon=True)
            fig.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        with kolom_grafik_2:
            st.markdown('<div class="section-title">Sebaran Kategori Nilai Prediksi</div>', unsafe_allow_html=True)
            kategori = hasil_dataset["nilai_akhir_prediksi"].apply(kategori_output)
            urutan_kategori = ["Rendah", "Sedang", "Tinggi"]
            jumlah_kategori = kategori.value_counts().reindex(urutan_kategori, fill_value=0)

            fig, ax = plt.subplots(figsize=(6, 4.2))
            fig.patch.set_facecolor("white")
            ax.set_facecolor("#fbfcfc")
            bars = ax.bar(jumlah_kategori.index, jumlah_kategori.values, width=0.58)
            ax.set_ylabel("Jumlah pelamar")
            ax.set_title("Kategori output fuzzy")
            ax.grid(axis="y", alpha=0.22)
            ax.set_axisbelow(True)
            for bar, jumlah in zip(bars, jumlah_kategori.values):
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.25,
                    str(int(jumlah)),
                    ha="center",
                    va="bottom",
                    fontweight="bold",
                )
            ax.set_ylim(0, max(1, int(jumlah_kategori.max()) + 4))
            fig.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        st.markdown(
            '<div class="info-note">Nilai acuan pada dataset digunakan sebagai pembanding evaluasi. MAE dan RMSE menunjukkan selisih prediksi terhadap nilai acuan, bukan jaminan ketepatan keputusan penerimaan di dunia nyata.</div>',
            unsafe_allow_html=True,
        )


# =============================================================
# 6. HALAMAN HITUNG REKOMENDASI
# =============================================================

elif halaman == "🧮 Seleksi Mahasiswa":
    tampilkan_header(
        "Hitung Rekomendasi Seleksi",
        "Masukkan nilai rapor dan tes tulis untuk memperoleh hasil inferensi fuzzy Mamdani.",
    )

    st.markdown('<div class="section-title">Data Nilai Calon Mahasiswa</div>', unsafe_allow_html=True)
    kolom_input_1, kolom_input_2 = st.columns(2)

    with kolom_input_1:
        rapor = st.number_input(
            "Nilai Rapor",
            min_value=0.0,
            max_value=100.0,
            value=70.0,
            step=1.0,
        )

    with kolom_input_2:
        tes = st.number_input(
            "Nilai Tes Tulis",
            min_value=0.0,
            max_value=100.0,
            value=80.0,
            step=1.0,
        )

    if st.button("Hitung Rekomendasi", type="primary", use_container_width=True):
        try:
            hasil = fe.proses_fuzzy(rapor, tes)
            st.session_state.hasil_terakhir = hasil

            st.session_state.riwayat_seleksi.insert(
                0,
                {
                    "waktu": pd.Timestamp.now().strftime("%d-%m-%Y %H:%M:%S"),
                    "nilai_rapor": rapor,
                    "nilai_tes_tulis": tes,
                    "nilai_akhir": hasil["nilai_akhir"],
                    "keputusan": hasil["keputusan"],
                },
            )
        except Exception as error:
            st.error(f"Perhitungan gagal: {error}")

    hasil = st.session_state.hasil_terakhir

    if hasil is not None:
        st.divider()
        st.markdown('<div class="section-title">Hasil Rekomendasi</div>', unsafe_allow_html=True)

        kartu_hasil_1, kartu_hasil_2 = st.columns(2)
        with kartu_hasil_1:
            buat_kartu("Nilai akhir fuzzy", format_angka(hasil["nilai_akhir"]))
        with kartu_hasil_2:
            buat_kartu("Keputusan berdasarkan ambang 60", hasil["keputusan"])

        if hasil["keputusan"] == "DITERIMA":
            st.success("Nilai akhir memenuhi ambang penerimaan simulasi.")
        else:
            st.warning("Nilai akhir belum memenuhi ambang penerimaan simulasi.")

        with st.expander("Lihat detail inferensi Mamdani", expanded=True):
            st.markdown("**Fuzzifikasi**")
            data_fuzzifikasi = []
            for variabel, daftar_derajat in hasil["fuzzifikasi"].items():
                nama_variabel = "Nilai Rapor" if variabel == "rapor" else "Nilai Tes Tulis"
                for label, derajat in daftar_derajat.items():
                    data_fuzzifikasi.append(
                        {
                            "Variabel": nama_variabel,
                            "Kategori": label,
                            "Derajat Keanggotaan": round(derajat, 4),
                        }
                    )
            st.dataframe(pd.DataFrame(data_fuzzifikasi), use_container_width=True, hide_index=True)

            st.markdown("**Aktivasi aturan (operator AND = MIN)**")
            st.dataframe(pd.DataFrame(hasil["aturan"]), use_container_width=True, hide_index=True)

            st.markdown("**Agregasi dan defuzzifikasi**")
            fig, ax = plt.subplots(figsize=(9, 3.6))
            fig.patch.set_facecolor("white")
            ax.set_facecolor("#fbfcfc")
            ax.plot(
                hasil["inferensi"]["domain"],
                hasil["inferensi"]["agregasi"],
                linewidth=2,
                label="Hasil agregasi",
            )
            ax.axvline(
                hasil["nilai_akhir"],
                linestyle="--",
                linewidth=1.5,
                label=f"Centroid = {hasil['nilai_akhir']:.2f}",
            )
            ax.set_xlabel("Nilai output")
            ax.set_ylabel("Derajat keanggotaan")
            ax.set_xlim(0, 100)
            ax.set_ylim(0, 1.05)
            ax.grid(True, alpha=0.22)
            ax.legend()
            fig.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)


elif halaman == "📋 Dataset Pelamar":
    tampilkan_header(
        "Dataset Calon Mahasiswa",
        "Data pengujian yang digunakan untuk menjalankan dan mengevaluasi sistem fuzzy.",
    )

    if not data_tersedia:
        st.error(f"Dataset tidak tersedia: {pesan_error_dataset}")
    else:
        st.markdown('<div class="section-title">Data dan hasil prediksi</div>', unsafe_allow_html=True)
        st.caption(f"Jumlah data: {len(hasil_dataset)} pelamar")
        st.dataframe(hasil_dataset, use_container_width=True, hide_index=True)

        csv_dataset = hasil_dataset.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "⬇️ Unduh dataset dan hasil prediksi (CSV)",
            data=csv_dataset,
            file_name="hasil_prediksi_seleksi_fuzzy.csv",
            mime="text/csv",
            use_container_width=True,
        )

elif halaman == "🕘 Riwayat & Ekspor":
    tampilkan_header(
        "Riwayat Seleksi dan Ekspor",
        "Daftar perhitungan yang dilakukan selama sesi aplikasi ini berlangsung.",
    )

    riwayat = st.session_state.riwayat_seleksi

    if riwayat:
        riwayat_df = pd.DataFrame(riwayat)
        st.dataframe(riwayat_df, use_container_width=True, hide_index=True)

        csv_riwayat = riwayat_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "⬇️ Ekspor riwayat ke CSV",
            data=csv_riwayat,
            file_name="riwayat_seleksi_fuzzy.csv",
            mime="text/csv",
        )

        if st.button("Hapus riwayat sesi", type="secondary"):
            st.session_state.riwayat_seleksi = []
            st.rerun()
    else:
        st.info("Belum ada riwayat perhitungan. Buka menu Hitung Rekomendasi untuk memulai seleksi.")

elif halaman == "ℹ️ Tentang Sistem":
    tampilkan_header(
        "Tentang Sistem",
        "Informasi singkat mengenai model dan proses perhitungan yang digunakan.",
    )

    st.markdown("### Sistem Seleksi Penerimaan Mahasiswa Baru")
    st.write(
        "Aplikasi ini merupakan sistem pendukung simulasi seleksi calon mahasiswa "
        "menggunakan dua variabel input, yaitu Nilai Rapor dan Nilai Tes Tulis. "
        "Keduanya diproses menggunakan metode Fuzzy Mamdani."
    )

    st.markdown("### Variabel sistem")
    tabel_variabel = pd.DataFrame(
        [
            {"Variabel": "Nilai Rapor", "Jenis": "Input", "Rentang": "0–100", "Kategori": "Rendah, Sedang, Tinggi"},
            {"Variabel": "Nilai Tes Tulis", "Jenis": "Input", "Rentang": "0–100", "Kategori": "Rendah, Sedang, Tinggi"},
            {"Variabel": "Nilai Akhir", "Jenis": "Output", "Rentang": "0–100", "Kategori": "Rendah, Sedang, Tinggi"},
        ]
    )
    st.dataframe(tabel_variabel, use_container_width=True, hide_index=True)

    st.markdown("### Tahapan metode Mamdani")
    st.markdown(
        "1. **Fuzzifikasi:** mengubah nilai crisp menjadi derajat keanggotaan.\n"
        "2. **Inferensi:** mengevaluasi sembilan aturan menggunakan operator MIN.\n"
        "3. **Agregasi:** menggabungkan keluaran aturan menggunakan operator MAX.\n"
        "4. **Defuzzifikasi:** menghitung nilai tegas menggunakan metode Centroid."
    )

    st.markdown(
        f'<div class="info-note">Ambang keputusan pada aplikasi: nilai akhir ≥ {fe.AMBANG_KELULUSAN} dinyatakan DITERIMA dalam simulasi. Hasil sistem bukan keputusan resmi institusi pendidikan.</div>',
        unsafe_allow_html=True,
    )

st.markdown("<hr>", unsafe_allow_html=True)
st.caption("SIPENA | Sistem Penentuan Nilai Akhir Seleksi Penerimaan Mahasiswa Baru | Logika Fuzzy Mamdani")
