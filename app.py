import streamlit as st

st.set_page_config(page_title="Bangun Datar", page_icon="📐")

st.title("Aplikasi perhitungan bangun datar")
st.write("Silahkan pilih menu di samping untuk memulai")

def luas_persegi(sisi):
    return sisi * sisi

def luas_segitiga(alas, tinggi):
    return 0.5 * alas * tinggi

def luas_lingkaran(jari_jari):
    return 3.14 * jari_jari * jari_jari

# Sidebar
menu = st.sidebar.selectbox("Pilih bangun datar", ("Luas Persegi", "Luas Segitiga", "Luas Lingkaran"))

if menu == "Luas Persegi":
    st.header("Luas Persegi")

    # Image
    st.image("data:image/webp;base64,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", caption="Rumus Luas Persegi", width=300)

    # Input
    sisi = st.number_input("Masukkan panjang sisi persegi", min_value=0)
    if st.button("Hitung"):
        luas = luas_persegi(sisi)
        st.write(f"Luas persegi dengan sisi {sisi} adalah {luas}")

elif menu == "Luas Segitiga":
    st.header("Luas Segitiga")

    # Image
    st.image("https://idschool.net/wp-content/uploads/2018/03/Rumus-Luas-Segitiga.png", caption="Rumus Luas Segitiga", width=300)

    # Input
    alas = st.number_input("Masukkan panjang alas segitiga", min_value=0)
    tinggi = st.number_input("Masukkan panjang tinggi segitiga", min_value=0)
    if st.button("Hitung"):
        luas = luas_segitiga(alas, tinggi)
        st.write(f"Luas segitiga dengan alas {alas} dan tinggi {tinggi} adalah {luas}")
    
elif menu == "Luas Lingkaran":
    st.header("Luas Lingkaran")

    # Image
    st.image("https://cerdika.com/wp-content/uploads/2021/04/Luas-Lingkaran.jpg", caption="Rumus Luas Lingkaran", width=300)

    # Input
    jari_jari = st.number_input("Masukkan panjang jari-jari lingkaran", min_value=0)
    if st.button("Hitung"):
        luas = luas_lingkaran(jari_jari)
        st.write(f"Luas lingkaran dengan jari-jari {jari_jari} adalah {luas}")


