import os
from datetime import date
import pandas as pd
import streamlit as st
import background as bg

st.set_page_config(page_title="Pendaftaran Online", page_icon="🏥")
bg.set_url_background("https://lintaspriangan.com/wp-content/uploads/2026/10/Pendaftaran-Online-RSUD-Banjar.jpg")

FILE = "pendaftaran.csv"
KOLOM = ["Antrean", "Nama", "NIK", "HP", "Jenis", "Poli", "Dokter", "Tanggal", "Jam", "Keluhan"]
JAM = ["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "15:00"]
DOKTER = {
    "Poli Umum": ["dr. Huda Nur Rabbani", "dr. Reza Maulana"],
    "Poli Gigi": ["drg. Risma Syahrani", "drg. Arizal Muhamad Ridwan"],
    "Poli Anak": ["dr. Zhera Al Taqiyya, Sp.A", "dr. Muhammad Faqih Zain"],
    "Poli Kandungan": ["dr. Kurnia Nurisma, Sp.OG", "dr. Muhamad Syamil, Sp.OG"],
}

df = pd.read_csv(FILE, dtype=str) if os.path.exists(FILE) else pd.DataFrame(columns=KOLOM)

st.title("🏥 Pendaftaran Pasien Online")

poli = st.selectbox("Poli tujuan", list(DOKTER))
dokter = st.selectbox("Dokter", DOKTER[poli])

with st.form("daftar", clear_on_submit=True):
    nama = st.text_input("Nama lengkap")
    nik = st.text_input("NIK (16 digit)", max_chars=16)
    hp = st.text_input("No HP")
    jenis = st.radio("Jenis pasien", ["Umum", "BPJS"], horizontal=True)
    tgl = st.date_input("Tanggal berobat", min_value=date.today())
    jam = st.selectbox("Jam kunjungan", JAM)
    keluhan = st.text_area("Keluhan")
    kirim = st.form_submit_button("Daftar")

if kirim:
    tgl = str(tgl)
    if not nama.strip() or not hp:
        st.error("Nama dan No HP wajib diisi.")
    elif not nik.isdigit() or len(nik) != 16:
        st.error("NIK harus 16 digit angka.")
    elif ((df.NIK == nik) & (df.Tanggal == tgl) & (df.Poli == poli)).any():
        st.warning("Kamu sudah daftar di poli dan tanggal yang sama.")
    elif ((df.Tanggal == tgl) & (df.Dokter == dokter) & (df.Jam == jam)).any():
        st.warning("Jam itu sudah penuh, pilih jam lain ya.")
    else:
        urut = ((df.Tanggal == tgl) & (df.Poli == poli)).sum() + 1
        nomor = f"{poli[5]}-{urut:03d}" 

        df.loc[len(df)] = [nomor, nama.title(), nik, hp, jenis, poli, dokter, tgl, jam, keluhan]
        df.to_csv(FILE, index=False)

        st.success(f"Berhasil! Nomor antrean kamu: {nomor}")
        bukti = f"No Antrean: {nomor}\nNama: {nama.title()}\n{poli} - {dokter}\n{tgl} jam {jam}"
        st.download_button("Unduh bukti", bukti, file_name=f"bukti_{nomor}.txt")