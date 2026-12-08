"""Tampilan halaman Kamera & Panduan Memotret Daun."""
import streamlit as st

_SVG_STEP1 = """
<svg viewBox="0 0 260 130" width="100%" height="125" xmlns="http://www.w3.org/2000/svg">
  <rect width="260" height="130" fill="#E8D8C3"/>
  <rect x="34" y="14" width="192" height="102" rx="8" fill="#FFFFFF" stroke="#D5D8CE" stroke-width="2"/>
  <path d="M85 88 C95 45, 145 30, 178 42 C168 78, 125 98, 85 88 Z" fill="#5FA846"/>
  <path d="M76 92 L172 44" stroke="#2F5D34" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M110 74 L106 58 M132 63 L126 48 M152 54 L145 42 M115 72 L132 76 M136 62 L152 65" stroke="#2F5D34" stroke-width="1.5" stroke-linecap="round"/>
</svg>
"""

_SVG_STEP2 = """
<svg viewBox="0 0 260 130" width="100%" height="125" xmlns="http://www.w3.org/2000/svg">
  <rect width="260" height="130" fill="#FFF7E0"/>
  <circle cx="52" cy="34" r="18" fill="#F9D56E"/>
  <path d="M52 8 V14 M52 54 V60 M26 34 H32 M72 34 H78 M34 16 L38 20 M66 48 L70 52 M70 16 L66 20 M38 48 L34 52" stroke="#EE8A3A" stroke-width="2.5" stroke-linecap="round"/>
  <polygon points="66,42 150,74 115,108" fill="#F9D56E" opacity="0.28"/>
  <rect x="78" y="68" width="136" height="48" rx="6" fill="#FFFFFF" stroke="#E0DEC8" stroke-width="2"/>
  <path d="M114 102 C122 80, 154 74, 176 82 C168 100, 140 108, 114 102 Z" fill="#5FA846"/>
  <path d="M108 104 L172 83" stroke="#2F5D34" stroke-width="2" stroke-linecap="round"/>
</svg>
"""

_SVG_STEP3 = """
<svg viewBox="0 0 260 130" width="100%" height="125" xmlns="http://www.w3.org/2000/svg">
  <rect width="260" height="130" fill="#F2F4EB"/>
  <rect x="46" y="54" width="168" height="66" rx="8" fill="#FFFFFF" stroke="#D5D8CE" stroke-width="2"/>
  <path d="M98 104 C108 76, 144 68, 168 78 C160 102, 128 112, 98 104 Z" fill="#5FA846"/>
  <rect x="86" y="10" width="88" height="40" rx="8" fill="#3B2A20"/>
  <rect x="92" y="15" width="76" height="30" rx="4" fill="#E3F3D8"/>
  <path d="M116 36 C122 24, 138 22, 148 26 C144 35, 130 39, 116 36 Z" fill="#5FA846"/>
  <line x1="130" y1="50" x2="130" y2="74" stroke="#2E7D32" stroke-width="2" stroke-dasharray="4 3"/>
</svg>
"""


def render_camera_page(on_analyze):
    st.session_state.setdefault("camera_ready", False)
    st.session_state.setdefault("scan_mode", "Kamera")

    if not st.session_state.camera_ready:
        # ---- Header Bar Panduan
        h_left, h_right = st.columns([3, 1])
        with h_left:
            st.markdown(
                '<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">'
                '<span class="b-pill-top" style="margin:0;"><span class="ms-icon">photo_camera</span> Panduan Memindai Daun</span>'
                '<span style="font-family:Fredoka,sans-serif;font-size:1.55rem;font-weight:700;color:#3B2A20;">Cara Memotret Daun</span>'
                '</div>',
                unsafe_allow_html=True,
            )
        with h_right:
            st.markdown(
                '<div style="text-align:right;">'
                '<span class="b-num-pill" style="padding:5px 12px;"><span class="ms-icon">menu_book</span> IPAS Kelas 3–4</span>'
                '</div>',
                unsafe_allow_html=True,
            )

        # ---- Banner Pesan dari Si Dauni
        st.markdown(
            '<div class="c-dauni-banner">'
            '<div class="c-dauni-avatar"><span class="ms-icon">eco</span></div>'
            '<div>'
            '<span class="b-num-pill" style="background:#FFFFFF;color:#2E7D32;">'
            '<span class="ms-icon">eco</span> Pesan dari Si Dauni</span>'
            '<div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.08rem;color:#1E4222;margin-top:4px;">'
            'Hai Teman Peneliti! Ikuti 3 langkah mudah ini ya! Biar daunmu terdeteksi super cepat &amp; akurat!'
            '</div></div></div>',
            unsafe_allow_html=True,
        )

        # ---- 3 Langkah Memotret
        c1, c2, c3 = st.columns(3, gap="medium")
        with c1:
            with st.container(border=True):
                st.markdown(
                    '<div class="c-step-top">'
                    '<span class="c-step-num">1</span>'
                    '<span class="m-pill m-pill-new"><span class="ms-icon">contrast</span> Kontras Jelas</span>'
                    '</div>'
                    f'<div class="c-illus">{_SVG_STEP1}</div>'
                    '<div class="m-title" style="margin-bottom:4px;">Letakkan di Kertas Putih</div>'
                    '<div style="font-size:.84rem;color:#5C5346;">Alasi satu daun dengan selembar kertas putih polos bersih.</div>',
                    unsafe_allow_html=True,
                )

        with c2:
            with st.container(border=True):
                st.markdown(
                    '<div class="c-step-top">'
                    '<span class="c-step-num">2</span>'
                    '<span class="m-pill m-pill-prog"><span class="ms-icon">wb_sunny</span> Cahaya Terang</span>'
                    '</div>'
                    f'<div class="c-illus">{_SVG_STEP2}</div>'
                    '<div class="m-title" style="margin-bottom:4px;">Cari Tempat Terang</div>'
                    '<div style="font-size:.84rem;color:#5C5346;">Dekat jendela atau nyalakan lampu belajar ya!</div>'
                    '<div class="c-light-ok"><span class="ms-icon">check_circle</span> Cahaya merata &amp; bebas bayangan</div>',
                    unsafe_allow_html=True,
                )

        with c3:
            with st.container(border=True):
                st.markdown(
                    '<div class="c-step-top">'
                    '<span class="c-step-num">3</span>'
                    '<span class="m-pill m-pill-new"><span class="ms-icon">stay_current_landscape</span> Sejajar 90°</span>'
                    '</div>'
                    f'<div class="c-illus">{_SVG_STEP3}</div>'
                    '<div class="m-title" style="margin-bottom:4px;">Pegang Kamera Lurus &amp; Pas</div>'
                    '<div style="font-size:.84rem;color:#5C5346;">Arahkan pas di atas daun, pastikan seluruh daun tidak terpotong.</div>',
                    unsafe_allow_html=True,
                )

        # ---- Tips bar + tombol buka kamera
        t_left, t_right = st.columns([2, 1], gap="medium")
        with t_left:
            st.markdown(
                '<div class="c-tips-bar" style="margin:0;">'
                '<span class="c-tips-icon"><span class="ms-icon">lightbulb</span></span>'
                '<div style="font-size:.86rem;color:#3B2A20;">'
                '<b>Tips dari Si Dauni:</b> Jangan sampai bayangan tangan atau kamera menutupi daunmu ya!'
                '</div></div>',
                unsafe_allow_html=True,
            )
        with t_right:
            if st.button("Siap, Buka Kamera!", icon=":material/photo_camera:", type="primary", use_container_width=True):
                st.session_state.camera_ready = True
                st.rerun()
        return

    # ---- Halaman Kamera Pindai Daun (2 kolom)
    hdr_l, hdr_r = st.columns([2.3, 1])
    with hdr_l:
        st.markdown(
            '<div style="font-family:Fredoka,sans-serif;font-size:1.6rem;font-weight:700;color:#3B2A20;">Kamera Pindai Daun</div>'
            '<div style="font-size:.88rem;color:#5C5346;margin-bottom:10px;">Letakkan daun di atas kertas putih polos agar tulang daun terlihat jelas.</div>',
            unsafe_allow_html=True,
        )
    with hdr_r:
        st.markdown(
            '<div style="text-align:right;margin-top:6px;">'
            '<span class="b-pill-top" style="margin:0;"><span class="ms-icon">auto_awesome</span> Siap Belajar IPAS</span>'
            '</div>',
            unsafe_allow_html=True,
        )

    left_col, right_col = st.columns([1.85, 1], gap="large")
    img_bytes = None

    with left_col:
        with st.container(border=True):
            st.markdown(
                '<div class="c-vf-bar">'
                '<div style="display:flex;gap:6px;align-items:center;">'
                '<span class="b-pill-top" style="margin:0;"><span class="ms-icon">wb_sunny</span> Cahaya Baik</span>'
                '<span class="m-pill m-pill-prog">IPAS</span>'
                '</div>'
                '<span class="b-num-pill"><span class="ms-icon">center_focus_strong</span> Arahkan kamera ke daun di atas kertas</span>'
                '</div>',
                unsafe_allow_html=True,
            )
            if st.session_state.scan_mode == "Kamera":
                shot = st.camera_input("Arahkan kamera ke daun", label_visibility="collapsed")
                if shot is not None:
                    img_bytes = shot.getvalue()
            else:
                up = st.file_uploader("Pilih foto daun dari galeri", type=["jpg", "jpeg", "png"])
                if up is not None:
                    st.image(up, use_container_width=True)
                    img_bytes = up.getvalue()

            if img_bytes is not None:
                st.markdown(
                    '<div style="text-align:center;">'
                    '<span class="c-ready-pill"><span class="ms-icon">check_circle</span> Foto Siap! Tekan Pindai Daun untuk Menganalisis</span>'
                    '</div>',
                    unsafe_allow_html=True,
                )

    with right_col:
        with st.container(border=True):
            st.button(
                "Pindai Daun",
                icon=":material/photo_camera:",
                type="primary",
                disabled=img_bytes is None,
                use_container_width=True,
                key="btn_pindai_daun",
                on_click=on_analyze,
                args=(img_bytes,) if img_bytes is not None else (),
            )
            if img_bytes is None:
                st.caption("Ambil foto atau unggah gambar di sebelah kiri terlebih dahulu.")

            b1, b2 = st.columns(2)
            with b1:
                if st.session_state.scan_mode == "Kamera":
                    if st.button("Galeri", icon=":material/photo_library:", use_container_width=True):
                        st.session_state.scan_mode = "Galeri"
                        st.rerun()
                else:
                    if st.button("Kamera", icon=":material/photo_camera:", use_container_width=True):
                        st.session_state.scan_mode = "Kamera"
                        st.rerun()
            with b2:
                if st.button("Panduan", icon=":material/help:", use_container_width=True):
                    st.session_state.camera_ready = False
                    st.rerun()

        with st.container(border=True):
            st.markdown(
                '<div style="display:flex;align-items:center;gap:8px;">'
                '<span class="c-tips-icon"><span class="ms-icon">lightbulb</span></span>'
                '<span style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.05rem;color:#3B2A20;">Tips Pindai Cepat</span>'
                '</div>'
                '<ul class="c-quick-list">'
                '<li><span class="ms-icon" style="color:#2E7D32;font-size:1rem;">check</span> Pakai kertas putih polos sebagai alas daun.</li>'
                '<li><span class="ms-icon" style="color:#2E7D32;font-size:1rem;">check</span> Pastikan tangan tidak menutupi cahaya lampu.</li>'
                '<li><span class="ms-icon" style="color:#2E7D32;font-size:1rem;">check</span> Paskan satu daun utuh di tengah bingkai.</li>'
                '</ul>',
                unsafe_allow_html=True,
            )
