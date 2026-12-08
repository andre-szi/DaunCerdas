"""Tampilan halaman Misi Detektif Daun."""
import streamlit as st

_MISSION_ICONS = {
    "menyirip_2": "search",
    "tepi_bergerigi_1": "content_cut",
    "daun_ramping_1": "straighten",
    "tulang_sejajar_1": "eco",
    "hijau_80_1": "palette",
}


def render_missions(missions, level, on_navigate, camera_page):
    done_count = sum(1 for m in missions if m["is_completed"])
    total_count = len(missions)
    earned_badges = [m for m in missions if m["is_completed"]]
    avail_stars = (total_count - done_count) * 2 + done_count * 3

    # ---- Hero Header + Pemandu Alam Si Dauni
    with st.container(border=True):
        left, right = st.columns([1.45, 1], gap="medium")
        with left:
            st.markdown(
                f'<div class="m-hero-title">Misi Detektif Daun '
                f'<span class="m-lvl-pill"><span class="ms-icon">military_tech</span> Tingkat {level}</span></div>'
                f'<div class="m-hero-sub">Selesaikan misi pengamatan ini untuk mengoleksi lencana penjelajah alam!</div>'
                f'<div class="m-hero-stats">'
                f'<span class="m-stat-ok"><span class="ms-icon">check_circle</span> {done_count} Misi Tuntas</span>'
                f'<span class="m-stat-star"><span class="ms-icon">star</span> {avail_stars} Bintang Tersedia</span>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with right:
            st.markdown(
                '<div class="m-guide-box">'
                '<div class="m-guide-avatar"><span class="ms-icon">eco</span></div>'
                '<div>'
                '<div style="font-size:.72rem;font-weight:800;color:#2E7D32;letter-spacing:.04em;">PEMANDU ALAM</div>'
                '<div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.05rem;color:#3B2A20;">Si Dauni</div>'
                '<div style="font-size:.82rem;color:#5C5346;line-height:1.35;">Ayo siapkan kaca pembesar dan temukan daun unik di sekitarmu!</div>'
                '</div></div>',
                unsafe_allow_html=True,
            )

    # ---- Daftar Misi Aktif
    st.markdown(
        f'<div class="m-sec-hdr">'
        f'<span class="m-sec-title">Daftar Misi Aktif</span>'
        f'<span class="m-sec-count">{total_count} Misi Tersedia</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    for start in range(0, total_count, 3):
        row_items = missions[start:start + 3]
        cols = st.columns(3, gap="medium")
        for idx, (col, m) in enumerate(zip(cols, row_items), start=start + 1):
            icon_name = _MISSION_ICONS.get(m["mission_id"], "eco")
            pct = int(round(100 * m["progress"] / max(m["target"], 1)))
            with col:
                with st.container(border=True):
                    if m["is_completed"]:
                        pill_html = '<span class="m-pill m-pill-done"><span class="ms-icon">check_circle</span> Tuntas!</span>'
                    elif m["progress"] > 0:
                        pill_html = '<span class="m-pill m-pill-prog"><span class="ms-icon">assignment</span> Sedang Dikerjakan</span>'
                    else:
                        pill_html = '<span class="m-pill m-pill-new"><span class="ms-icon">check_circle</span> Tersedia Baru</span>'

                    st.markdown(
                        f'<div class="m-card-top">{pill_html}'
                        f'<span class="m-icon-sq"><span class="ms-icon">{icon_name}</span></span></div>'
                        f'<div class="m-num">Misi {idx}</div>'
                        f'<div class="m-title">{m["judul"]}</div>',
                        unsafe_allow_html=True,
                    )

                    if m["is_completed"]:
                        done_time = f'<div style="font-size:.75rem;color:#6B6455;font-weight:600;">Diraih {m["completed_at"]}</div>' if m.get("completed_at") else ""
                        st.markdown(
                            f'<div class="m-done-box">'
                            f'<span class="m-trophy"><span class="ms-icon">emoji_events</span></span>'
                            f'<div><div>Lencana Berhasil Diraih!</div>{done_time}</div></div>',
                            unsafe_allow_html=True,
                        )
                        st.button(
                            "Selesai",
                            icon=":material/check_circle:",
                            disabled=True,
                            use_container_width=True,
                            key=f"m_btn_{m['mission_id']}",
                        )
                    elif m["progress"] > 0:
                        st.markdown(
                            f'<div class="m-prog-box">'
                            f'<div class="m-prog-row"><span>{m["progress"]}/{m["target"]} Daun Terkumpul</span>'
                            f'<span style="color:#2E7D32">{pct}%</span></div>'
                            f'<div class="m-prog-bar"><div class="m-prog-fill" style="width:{pct}%"></div></div>'
                            f'</div>'
                            f'<div class="m-reward-box"><span class="ms-icon" style="color:#E69A28">star</span> '
                            f'Lencana {m["badge_name"]}</div>',
                            unsafe_allow_html=True,
                        )
                        st.button(
                            "Lanjut Misi Ini",
                            icon=":material/arrow_forward:",
                            type="primary",
                            use_container_width=True,
                            on_click=on_navigate,
                            args=(camera_page,),
                            key=f"m_btn_{m['mission_id']}",
                        )
                    else:
                        st.markdown(
                            f'<div style="font-size:.86rem;color:#5C5346;margin-bottom:10px;min-height:40px;">{m["desk"]}</div>'
                            f'<div class="m-reward-box"><span class="ms-icon" style="color:#E69A28">star</span> '
                            f'Lencana {m["badge_name"]}</div>',
                            unsafe_allow_html=True,
                        )
                        st.button(
                            "Mulai Cari",
                            icon=":material/photo_camera:",
                            use_container_width=True,
                            on_click=on_navigate,
                            args=(camera_page,),
                            key=f"m_btn_{m['mission_id']}",
                        )

    # ---- Lencana yang Sudah Kamu Kumpulkan
    st.markdown(
        f'<div class="m-sec-hdr">'
        f'<span class="m-sec-title">Lencana yang Sudah Kamu Kumpulkan</span>'
        f'<span class="m-sec-count" style="color:#2E7D32">{len(earned_badges)} Lencana Terkumpul</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    if not earned_badges:
        st.info("Belum ada lencana yang terkumpul. Selesaikan misi di atas untuk meraih lencana pertamamu!", icon=":material/military_tech:")
        return

    for start in range(0, len(earned_badges), 3):
        row_badges = earned_badges[start:start + 3]
        b_cols = st.columns(3, gap="medium")
        for col, m in zip(b_cols, row_badges):
            icon_name = _MISSION_ICONS.get(m["mission_id"], "military_tech")
            sub = m["judul"] if not m.get("completed_at") else f'{m["judul"]} · {m["completed_at"]}'
            with col:
                st.markdown(
                    f'<div class="m-badge-card">'
                    f'<span class="m-badge-icon"><span class="ms-icon">{icon_name}</span></span>'
                    f'<div>'
                    f'<div style="font-family:Fredoka,sans-serif;font-weight:700;color:#3B2A20;">{m["badge_name"]}</div>'
                    f'<div style="font-size:.78rem;color:#6B6455;">{sub}</div>'
                    f'</div></div>',
                    unsafe_allow_html=True,
                )
