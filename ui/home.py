import streamlit as st


HOME_STYLES = """
<style>
.stApp { background: #fff8f6; }
.main .block-container { max-width: 1180px; padding-top: 2rem; }
.home-badge {
  display: inline-block; padding: 8px 16px; border-radius: 999px;
  background: #9df898; color: #005312; font-size: .78rem;
  font-weight: 800; letter-spacing: .06em; margin-bottom: 12px;
}
.home-title { color: #2b160f; font-size: clamp(2.2rem, 5vw, 3.2rem); line-height: 1.1; }
.home-mission { color: #40493d; font-size: 1.12rem; margin: .8rem 0 1.2rem; }
.home-card {
  background: #fff; border: 2px solid #d5e8ce; border-radius: 22px;
  padding: 1.35rem; box-shadow: 0 4px 0 #bfcab9; height: 100%;
}
.home-card-warm { background: #fff1ec; }
.home-mascot {
  font-size: 7rem; line-height: 1; text-align: center;
  filter: drop-shadow(0 8px 8px rgba(20, 75, 30, .15));
}
.home-quote {
  border: 2px solid #82db7e; border-radius: 16px; padding: 1rem;
  background: #fff; text-align: center; color: #2b160f;
}
.home-level {
  display: inline-block; border-radius: 999px; padding: .65rem 1rem;
  margin-top: 1rem; background: #feb300; color: #604100; font-weight: 800;
}
.home-feature {
  background: #fff; border: 2px solid #9df898; border-radius: 22px;
  padding: 1.4rem; box-shadow: 0 4px 0 #bfcab9; margin-top: 1.7rem;
}
.home-feature-icon {
  font-size: 4.5rem; text-align: center; line-height: 1.1;
  background: #fff1ec; border-radius: 16px; padding: 1rem;
}
.home-muted { color: #596356; }
div[data-testid="stButton"] > button[kind="primary"] {
  min-height: 3.5rem; border-radius: 16px; font-weight: 800;
  background: #ca4a20; border-color: #ca4a20;
  box-shadow: 0 5px 0 #852300;
}
div[data-testid="stButton"] > button[kind="primary"]:hover {
  background: #b83d19; border-color: #b83d19;
}
</style>
"""


def render_home(saved_count, scan_count, level, on_navigate, pages):
    st.markdown(HOME_STYLES, unsafe_allow_html=True)
    hero, mascot = st.columns([1.25, 0.9], gap="large")

    with hero:
        st.markdown('<div class="home-badge">🍃 KURIKULUM MERDEKA</div>', unsafe_allow_html=True)
        st.markdown('<h1 class="home-title">Halo, Peneliti Cilik!</h1>', unsafe_allow_html=True)
        st.markdown(
            '<p class="home-mission">🔎 Misi hari ini: Amati tulang daun di taman sekolah!</p>',
            unsafe_allow_html=True,
        )
        st.button(
            "📷  Mulai Memindai Daun",
            type="primary",
            use_container_width=True,
            on_click=on_navigate,
            args=(pages["camera"],),
            key="home_scan_button",
        )

        card_columns = st.columns(3, gap="small")
        cards = [
            ("📖", "Koleksi Daunku", f"{saved_count} daun tersimpan", pages["book"]),
            ("🏆", "Misi Pengamatan", "Ayo selesaikan misi", pages["missions"]),
            ("🧑‍🏫", "Mode Guru", "Panduan dan LKPD", pages["teacher"]),
        ]
        for column, (icon, title, caption, destination) in zip(card_columns, cards):
            with column:
                with st.container(border=True):
                    st.markdown(f"### {icon} {title}")
                    st.caption(caption)
                    st.button(
                        "Buka",
                        use_container_width=True,
                        on_click=on_navigate,
                        args=(destination,),
                        key=f"home_open_{destination}",
                    )

    with mascot:
        with st.container(border=True):
            st.markdown(
                '<div class="home-quote">“Ayo cari daun di sekitarmu dan amati bersama Si Dauni!”</div>',
                unsafe_allow_html=True,
            )
            st.markdown('<div class="home-mascot">🍃</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div style="text-align:center"><span class="home-level">⭐ Penjelajah Daun Tingkat {level}</span></div>',
                unsafe_allow_html=True,
            )
            st.caption(f"Foto dipindai dalam sesi ini: {scan_count}")

    st.markdown(
        """
<div class="home-feature">
  <div style="font-size:.8rem;font-weight:800;color:#a83206">🌱 TEBAK TULANG DAUN</div>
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
