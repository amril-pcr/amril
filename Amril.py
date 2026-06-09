import streamlit as st

# 1. Konfigurasi Halaman (Tab Browser)
st.set_page_config(
    page_title="Amril Fatah - CV & Identitas",
    page_icon="🔧",
    layout="centered"
)

# 2. HERO SECTION (Header Profil)
st.title("🔧 Portofolio & CV Digital")
st.subheader("Amril Fatah")
st.caption("🚀 Mahasiswa Teknik Rekayasa Sistem Elektronika (TRSE) · Politeknik Caltex Riau")

# Membuat badge status menggunakan kontainer info
st.info("🟢 **Status:** Aktif Kuliah · Pekanbaru, Riau")

# 3. IDENTITAS DIRI
st.write("---")
st.header("📋 Identitas Diri")

col1, col2 = st.columns(2)
with col1:
    st.markdown("**Nama Lengkap:** Amril Fatah")
    st.markdown("**NIM:** 2420307003")
with col2:
    st.markdown("**Program Studi:** Teknik Rekayasa Sistem Elektronika")
    st.markdown("**Kampus:** Politeknik Caltex Riau")

st.markdown("""
> **Tentang Saya:** > Saya adalah mahasiswa TRSE yang memiliki minat besar di dunia coding (software) dan juga elektronika (hardware). Saya suka mempelajari hal baru, menyelesaikan masalah lewat baris kode, dan berniat membangun solusi teknologi yang berdampak di masa depan.
""")

# 4. KEAHLIAN & BIDANG (Menggunakan Expanders bawaan Streamlit)
st.write("---")
st.header("💻 Keahlian & Bidang")
st.write("Klik pada setiap keahlian untuk melihat detail deskripsi:")

with st.expander("💻 Coding & Programming"):
    st.write("Hobi sekaligus keahlian utama. Belajar membuat program dari dasar, menyelesaikan masalah lewat kode, dan terus eksplor teknologi baru setiap hari.")

with st.expander("⚡ Elektronika"):
    st.write("Bidang studi utama di TRSE. Memahami rangkaian elektronika, sistem kontrol, dan perangkat keras yang jadi fondasi engineer masa depan.")

with st.expander("🌐 Web Development"):
    st.write("Bisa bikin halaman web dari nol. Mulai dari struktur HTML, styling CSS, sampai interaksi dengan JavaScript — terus berkembang.")

with st.expander("🤖 Embedded System (Mikrokontroler)"):
    st.write("Belajar pemrograman mikrokontroler sebagai bagian dari kuliah TRSE. Dasar untuk membangun perangkat IoT dan sistem otomasi.")

with st.expander("🔍 Problem Solving"):
    st.write("Suka tantangan teknis. Terlatih berpikir sistematis untuk mencari akar masalah dan solusi yang tepat — baik di kode maupun di kehidupan nyata.")

with st.expander("📡 Jaringan Dasar & IoT"):
    st.write("Pemahaman dasar jaringan komputer dan konsep IoT yang dipelajari sebagai bagian dari kurikulum TRSE Politeknik Caltex Riau.")


# 5. HOBI
st.write("---")
st.header("🎣 Hobi & Waktu Luang")

hobi_col1, hobi_col2 = st.columns(2)
with hobi_col1:
    st.subheader("💻 Coding")
    st.write("Ngetik kode itu refreshing. Mulai dari bikin project kecil sampai eksplorasi framework baru — tiap baris kode itu kepuasan tersendiri.")
    st.write("`#WebDev` `#Python` `#SideProjects` `#Debugging` ")

with hobi_col2:
    st.subheader("🎣 Mancing")
    st.write("Mancing itu melatih kesabaran yang nggak ada duanya. Duduk di tepi sungai, nikmatin alam, nunggu ikan gigit kail — cara terbaik reset pikiran.")
    st.write("`#Sungai` `#Sabar` `#Outdoor` `#Healing` ")


# 6. ROADMAP & RENCANA MASA DEPAN
st.write("---")
st.header("🚀 Roadmap Rencana")

st.success("**Sekarang — Bangun Fondasi Kuat** \nAktif kuliah di TRSE PCR. Fokus menguasai dasar-dasar rekayasa sistem elektronika, coding, dan project nyata di laboratorium.")
st.info("**Tahap 2 — Project & Portofolio** \nBangun portofolio coding yang kuat. Target: punya minimal 5 project selesai sebelum semester 4 — mulai dari web app sampai embedded system sederhana.")
st.warning("**Tahap 3 — Magang Industri** \nTarget magang di perusahaan teknologi atau industri di Pekanbaru/Riau untuk menerapkan ilmu langsung di lapangan dan bangun koneksi.")
st.error("**Tahap 4 — Karir (Software / Systems Engineer)** \nSetelah lulus, berkarir sebagai engineer profesional yang menggabungkan keahlian coding dan elektronika.")


# 7. KONTAK
st.write("---")
st.header("📞 Hubungi Saya")
st.write("Ada project menarik atau mau diskusi soal coding dan elektronika?")

# Menampilkan nomor HP dalam blok kode agar mudah disalin pembaca web
st.code("0897-1722-424", language="text")

st.caption("© 2026 Amril Fatah · TRSE Politeknik Caltex Riau · NIM 2420307003")