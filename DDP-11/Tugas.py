import streamlit as st

st.header("Estimasi Biaya Kos Perbulan")
nama = st.text_input("Nama Penyewa")
jenis_kelamin = st.radio("jenis kelamin", ["Laki laki", "Perempuan"])

# 4 Widget Input
kos = st.number_input("Biaya kos per bulan", min_value=0, value=700000)
makan = st.number_input("Biaya makan per hari", min_value=0, value=25000)
laundry = st.number_input("Biaya laundry per minggu", min_value=0, value=20000)
transport = st.number_input("Biaya transport per hari", min_value=0, value=10000)

# Fungsi menghitung biaya
def hitung_biaya(kos, makan, laundry, transport):
    total = kos + (makan * 30) + (laundry * 4) + (transport * 30)
    return total

# Tombol hitung
if st.button("Hitung Biaya"):

    # Memanggil fungsi
    total = hitung_biaya(kos, makan, laundry, transport)

    # Menampilkan hasil
    st.subheader("Hasil Perhitungan")
    st.metric("Total Biaya per Bulan", f"Rp {total:,.0f}")

    # Logika if else
    if total <= 1000000:
        st.success("Hemat Pangkal Kaya!")

    elif total <= 2000000:
        st.info("Kurang-kurangin self reward!.")

    else:
        st.warning("Pengeluaran kamu tergolong TINGGI!")

    # Grafik sederhana tanpa pandas
    st.subheader("Grafik Pengeluaran")

    st.bar_chart({
        "Biaya": {
            "Kos": kos,
            "Makan": makan * 30,
            "Laundry": laundry * 4,
            "Transport": transport * 30
        }
    })