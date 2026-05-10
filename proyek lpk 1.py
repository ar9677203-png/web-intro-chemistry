import streamlit as st

# Pengaturan Judul Halaman
st.set_page_config(page_title="Intro Chemistry", page_icon="🧪")

# Sidebar untuk Navigasi
st.sidebar.title("Menu Utama")
menu = st.sidebar.selectbox("Pilih Kategori:", ["Home", "Database Bahan", "IUPAC Rules", "Lab Safety"])

if menu == "Home":
    st.title("Selamat Datang di Intro Chemistry 🧪")
    st.write("Website ini mencakup informasi bahan kimia, reaksi, dan keselamatan kerja.")

elif menu == "Database Bahan":
    st.header("Database Bahan Kimia")
    search = st.text_input("Cari nama bahan (contoh: NaOH):")
    if search:
        st.write(f"Menampilkan data untuk: **{search}**")
        # Di sini nanti kita bisa hubungkan ke logika perhitungan kamu

elif menu == "IUPAC Rules":
    st.header("Kategori Penamaan IUPAC")
    sub_iupac = st.radio("Pilih Jenis:", ["Organik", "Anorganik"])
    if sub_iupac == "Organik":
        st.subheader("Tata Nama Organik")
        st.write("1. Tentukan rantai utama.\n2. Beri nomor dari yang terdekat dengan gugus fungsi.")
    else:
        st.subheader("Tata Nama Anorganik")
        st.write("Contoh: Senyawa Biner, Asam, dan Basa.")

elif menu == "Lab Safety":
    st.header("Laboratorium Safety ⚠️")
    st.warning("Penting: Selalu perhatikan piktogram bahaya sebelum bekerja!")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Flammable (Api)")
        # Kamu bisa panggil gambar simbol api di sini
        st.write("- Jauhkan dari panas.\n- Simpan di lemari kuning.")
    with col2:
        st.subheader("Corrosive")
        st.write("- Gunakan sarung tangan.\n- Hati-hati percikan ke mata.")
