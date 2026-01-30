import streamlit as st
from datetime import date
import urllib.parse

# Konfigurasi halaman
st.set_page_config(
    page_title="Pemesanan Tiket Bus",
    page_icon="🚌",
    layout="centered"
)

st.title("🚌 Pemesanan Tiket Bus")
st.subheader("Agen Bus Sumber Arta")

st.write("---")

# Data tujuan & bus
rute_bus = {
    "Slawi / Pekalongan": "Bus Dedy Jaya",
    "Pemalang / Randudongkal / Belik / Purbalingga / Wonosobo": "Bus 168 Trans",
    "Semarang / Pati / Kudus": "Bus Barxolid",
    "Solo / Wonogiri / Purwantoro / Pacitan / Manyaran / Pracimantoro": "Bus Sedya Mulya",
    "Jogja / Klaten": "Bus Gunung Harta",
    "Sragen / Ngawi / Purwodadi": "Bus Garuda Mas",
    " Magelang / jogja": "Handoyo"
}

# Form pemesanan
with st.form("form_tiket"):
    nama = st.text_input("Nama Pemesan")

    asal = st.selectbox(
        "Kota Asal",
        ["Agen Bus Sumber Arta – Kali Malang"]
    )

    tujuan = st.selectbox(
        "Tujuan Perjalanan",
        list(rute_bus.keys())
    )

    bus = rute_bus[tujuan]

    tanggal = st.date_input(
        "Tanggal Berangkat",
        min_value=date.today()
    )

    jumlah = st.number_input(
        "Jumlah Penumpang",
        min_value=1,
        max_value=10,
        step=1
    )

    submit = st.form_submit_button("🎟️ Pesan Tiket")

# Jika form disubmit
if submit:
    st.success("✅ Pemesanan berhasil!")

    ringkasan = f"""
*PEMESANAN TIKET BUS*

Nama Pemesan : {nama}
Asal         : {asal}
Tujuan       : {tujuan}
Bus          : {bus}
Tanggal      : {tanggal}
Penumpang    : {jumlah}

Silakan hubungi agen untuk konfirmasi & pembayaran.
Terima kasih 🙏
"""

    st.text(ringkasan)

    # Encode text untuk WhatsApp
    pesan_wa = urllib.parse.quote(ringkasan)

    # Link WhatsApp
    wa_link = f"https://wa.me/?text={pesan_wa}"

    st.write("### 📤 Bagikan ke WhatsApp")
    st.markdown(
        f"<a href='{wa_link}' target='_blank'>👉 Share ke WhatsApp</a>",
        unsafe_allow_html=True
    )

st.write("---")
st.caption("© Agen Bus Sumber Arta – Kali Malang")
