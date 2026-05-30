import streamlit as st

st.set_page_config(
    page_title="Matematika Geometri",
    page_icon="🏆"
)

with st.sidebar:
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.image("logo.png", width=500)

    st.title("Bangun Datar")

    pilihan = st.selectbox(
        "Pilihan Bangun Datar",
        [
            "Persegi",
            "Persegi Panjang",
            "Lingkaran",
            "Segitiga",
            "Jajar Genjang"
        ]
    )

    st.caption("dibuat dengan 🔥 oleh **Nafid Rifa'i Zen**")

match pilihan:
    case "Persegi":
        st.title("Persegi")
        st.markdown("Menghitung luas dan keliling `Persegi`")

        sisi = st.number_input("Masukkan sisi", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi

            st.snow()

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Luas", value=f"{luas:.2f}", border=True)

            with col2:
                st.metric("Keliling", value=f"{keliling:.2f}", border=True)

    case "Persegi Panjang":
        st.title("Persegi Panjang")
        st.markdown("Menghitung luas dan keliling `Persegi Panjang`")

        panjang = st.number_input("Masukkan panjang", min_value=0.0)
        lebar = st.number_input("Masukkan lebar", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)

            st.snow()

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Luas", value=f"{luas:.2f}", border=True)

            with col2:
                st.metric("Keliling", value=f"{keliling:.2f}", border=True)

    case "Lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung luas dan keliling `Lingkaran`")

        jari_jari = st.number_input("Masukkan jari-jari", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = 3.14 * jari_jari * jari_jari
            keliling = 2 * 3.14 * jari_jari

            st.snow()

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Luas", value=f"{luas:.2f}", border=True)

            with col2:
                st.metric("Keliling", value=f"{keliling:.2f}", border=True)

    case "Segitiga":
        st.title("Segitiga")
        st.markdown("Menghitung luas dan keliling `Segitiga`")

        alas = st.number_input("Masukkan alas", min_value=0.0)
        tinggi = st.number_input("Masukkan tinggi", min_value=0.0)
        sisi1 = st.number_input("Masukkan sisi 1", min_value=0.0)
        sisi2 = st.number_input("Masukkan sisi 2", min_value=0.0)
        sisi3 = st.number_input("Masukkan sisi 3", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = 0.5 * alas * tinggi
            keliling = sisi1 + sisi2 + sisi3

            st.snow()

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Luas", value=f"{luas:.2f}", border=True)

            with col2:
                st.metric("Keliling", value=f"{keliling:.2f}", border=True)

    case "Jajar Genjang":
        st.title("Jajar Genjang")
        st.markdown("Menghitung luas dan keliling `Jajar Genjang`")

        alas = st.number_input("Masukkan alas", min_value=0.0)
        tinggi = st.number_input("Masukkan tinggi", min_value=0.0)
        sisi_miring = st.number_input("Masukkan sisi miring", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = alas * tinggi
            keliling = 2 * (alas + sisi_miring)

            st.snow()

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Luas", value=f"{luas:.2f}", border=True)

            with col2:
                st.metric("Keliling", value=f"{keliling:.2f}", border=True)

    case _:
        st.error("Terjadi kesalahan")