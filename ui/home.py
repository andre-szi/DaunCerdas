import streamlit as st


def render_home(saved_count, scan_count, level, on_navigate, pages):
    
    hero, mascot = st.columns([1.25, 0.9], gap="large")

    with hero:
        st.markdown(
            '<div class="home-badge"><span class="ms-icon">eco</span> KURIKULUM MERDEKA</div>',
            unsafe_allow_html=True,
        )
        st.markdown('<h1 class="home-title">Halo, Peneliti Cilik!</h1>', unsafe_allow_html=True)
        st.markdown(
            '<p class="home-mission"><span class="ms-icon">search</span> Misi hari ini: Amati tulang daun di taman sekolah!</p>',
            unsafe_allow_html=True,
        )
        st.button(
            "Mulai Memindai Daun",
            icon=":material/photo_camera:",
            type="primary",
            use_container_width=True,
            on_click=on_navigate,
            args=(pages["camera"],),
            key="home_scan_button",
        )


    with mascot:
        with st.container(border=True):
            st.markdown(
                '<div class="home-quote">“Ayo cari daun di sekitarmu dan amati bersama Si Dauni!”</div>',
                unsafe_allow_html=True,
            )
            st.markdown('<div class="home-mascot"><span class="ms-icon">eco</span></div>', unsafe_allow_html=True)
            st.markdown(
                f'<div style="text-align:center"><span class="home-level"><span class="ms-icon">star</span> Penjelajah Daun Tingkat {level}</span></div>',
                unsafe_allow_html=True,
            )
            st.caption(f"Foto dipindai dalam sesi ini: {scan_count}")
        st.write("")
    card_columns = st.columns(3, gap="medium")
    cards = [
        ("menu_book", "Koleksi Daunku", f"{saved_count} daun tersimpan", pages["book"]),
        ("emoji_events", "Misi Pengamatan", "Ayo selesaikan misi", pages["missions"]),
        ("school", "Mode Guru", "Panduan dan LKPD", pages["teacher"]),
    ]
    for column, (icon, title, caption, destination) in zip(card_columns, cards):
        with column:
            with st.container(border=True):
                st.markdown(
                    f'<div class="mini-icon"><span class="ms-icon">{icon}</span></div>'
                    f'<div class="mini-title">{title}</div>'
                    f'<div class="mini-sub">{caption}</div>',
                    unsafe_allow_html=True,
                )
                st.button(
                    "Buka",
                    use_container_width=True,
                    on_click=on_navigate,
                    args=(destination,),
                    key=f"home_open_{destination}",
                )

    st.markdown(
        """
<div class="home-feature">
  <div style="font-size:.8rem;font-weight:800;color:#a83206"><span class="ms-icon">spa</span> TEBAK TULANG DAUN</div>
  <h2 style="margin:.5rem 0;color:#2b160f">Amati, tebak, lalu bandingkan</h2>
  <p class="home-muted">Perhatikan bentuk, tepi, dan tulang daun. Komputer hanya memberi petunjuk—kamu tetap perlu mengamati daun aslinya.</p>
</div>
""",
        unsafe_allow_html=True,
    )
    guide, stats = st.columns([1.4, 1], gap="large")
    with guide:
        st.markdown("#### Cara belajar dengan DaunCerdas")
        st.markdown(
            "1. **Amati** daun aslinya dulu.\n"
            "2. **Foto** satu daun dengan cahaya cukup dan latar polos.\n"
            "3. **Tebak** cirinya sebelum melihat hasil komputer.\n"
            "4. **Bandingkan** dua daun dan diskusikan buktinya."
        )
    with stats:
        st.metric("Daun tersimpan", saved_count)
        st.metric("Foto dipindai", scan_count)
    st.info("Komputer bisa keliru. Gunakan hasilnya sebagai bahan pengamatan, bukan keputusan botani.")
