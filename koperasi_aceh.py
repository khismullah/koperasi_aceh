import streamlit as st
import pandas as pd
import plotly.express as px

# Data Koperasi Sehat Aceh
data = [
    {"id": 1, "nama": "KSP Baitul Mal Aceh", "kabupaten": "Banda Aceh", "status": "Sehat", "skor": 85, "anggota": 1250, "aset": 2500000000, "jenis": "Simpan Pinjam"},
    {"id": 2, "nama": "Koperasi Nelayan Maju", "kabupaten": "Aceh Besar", "status": "Sehat", "skor": 82, "anggota": 890, "aset": 1800000000, "jenis": "Nelayan"},
    {"id": 3, "nama": "KUD Meukek Sejahtera", "kabupaten": "Aceh Selatan", "status": "Cukup Sehat", "skor": 75, "anggota": 2100, "aset": 3200000000, "jenis": "Unit Desa"},
    {"id": 4, "nama": "Koperasi Petani Koffie Gayo", "kabupaten": "Aceh Tengah", "status": "Sehat", "skor": 88, "anggota": 1680, "aset": 4500000000, "jenis": "Pertanian"},
    {"id": 5, "nama": "KSP Syariah Berkah", "kabupaten": "Pidie", "status": "Sehat", "skor": 80, "anggota": 956, "aset": 2100000000, "jenis": "Syariah"},
    {"id": 6, "nama": "Koperasi Wanita Mandiri", "kabupaten": "Lhokseumawe", "status": "Cukup Sehat", "skor": 73, "anggota": 425, "aset": 850000000, "jenis": "Wanita"},
    {"id": 7, "nama": "KUD Samudera Pasai", "kabupaten": "Aceh Utara", "status": "Sehat", "skor": 86, "anggota": 1850, "aset": 3800000000, "jenis": "Unit Desa"},
    {"id": 8, "nama": "Koperasi Tambak Udang", "kabupaten": "Aceh Timur", "status": "Cukup Sehat", "skor": 77, "anggota": 320, "aset": 1200000000, "jenis": "Perikanan"},
    {"id": 9, "nama": "KSP Baiturrahman", "kabupaten": "Aceh Barat", "status": "Sehat", "skor": 84, "anggota": 1150, "aset": 2800000000, "jenis": "Simpan Pinjam"},
    {"id": 10, "nama": "Koperasi Tani Subur", "kabupaten": "Bener Meriah", "status": "Sehat", "skor": 81, "anggota": 780, "aset": 1650000000, "jenis": "Pertanian"}
]

df = pd.DataFrame(data)

# ==================== DASHBOARD ====================
st.set_page_config(page_title="Koperasi Sehat Aceh", layout="wide")
st.title("📊 Dashboard Koperasi Sehat Provinsi Aceh")
st.write("Dinas Koperasi, Usaha Kecil dan Menengah Aceh - Data Terkini 2025")

# Filter
col1, col2, col3 = st.columns([3,2,2])
with col1:
    search = st.text_input("🔍 Cari nama koperasi", "")
with col2:
    kabupaten_filter = st.selectbox("📍 Pilih Kabupaten", ["Semua"] + sorted(df["kabupaten"].unique().tolist()))
with col3:
    status_filter = st.selectbox("📌 Pilih Status", ["Semua"] + df["status"].unique().tolist())

# Apply filter
filtered = df[
    df["nama"].str.contains(search, case=False) &
    ((df["kabupaten"] == kabupaten_filter) | (kabupaten_filter == "Semua")) &
    ((df["status"] == status_filter) | (status_filter == "Semua"))
]

# Statistik
total_koperasi = len(df)
koperasi_sehat = len(df[df["status"] == "Sehat"])
total_anggota = df["anggota"].sum()
total_aset = df["aset"].sum()

colA, colB, colC, colD = st.columns(4)
colA.metric("🏢 Total Koperasi", total_koperasi)
colB.metric("✅ Koperasi Sehat", koperasi_sehat)
colC.metric("👥 Total Anggota", f"{total_anggota:,}")
colD.metric("💰 Total Aset", f"Rp {total_aset/1_000_000_000:.1f} Miliar")

# ==================== Charts ====================
col1, col2 = st.columns(2)

with col1:
    st.subheader("📍 Distribusi Koperasi per Kabupaten")
    chart_kab = df.groupby(["kabupaten","status"]).size().reset_index(name="jumlah")
    fig_bar = px.bar(chart_kab, x="kabupaten", y="jumlah", color="status", barmode="group")
    st.plotly_chart(fig_bar, use_container_width=True)

with col2:
    st.subheader("📊 Proporsi Kesehatan Koperasi")
    chart_status = df["status"].value_counts().reset_index()
    chart_status.columns = ["status", "jumlah"]
    fig_pie = px.pie(chart_status, names="status", values="jumlah", color="status")
    st.plotly_chart(fig_pie, use_container_width=True)

# ==================== Tabel ====================
st.subheader(f"📑 Data Koperasi Sehat (Menampilkan {len(filtered)} dari {total_koperasi})")
st.dataframe(filtered, use_container_width=True)

st.markdown("---")
st.caption("Data Koperasi Sehat Provinsi Aceh - Dinas Koperasi, UKM Aceh | 2025")
