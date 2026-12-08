"""Tampilan halaman Hasil Pengamatan Daun."""
from datetime import datetime
import cv2
import streamlit as st


def render_results(
    r,
    tulang_opts,
    tulang_info,
    pertanyaan,
    variety_info,
    book,
    new_badges,
    on_save_entry,
    on_go_camera,
    on_go_compare,
):
    if not r:
        st.info("Belum ada foto yang dianalisis.", icon=":material/info:")
        st.button("Ke Kamera", icon=":material/photo_camera:", on_click=on_go_camera)
        return

    for msg in r.get("issues", []):
        (st.error if not r["ok"] else st.warning)(msg)
    if not r["ok"]:
        st.button("Foto Ulang", icon=":material/photo_camera:", type="primary", on_click=on_go_camera)
        return

    # ---- Header
    hl, hr = st.columns([2.4, 1])
    with hl:
        st.markdown(
            '<div style="font-size:.82rem;font-weight:700;color:#5C5346;">'
            '<span class="ms-icon">science</span> Hasil Pengamatan Ciri Daun</div>'
            '<div style="font-family:Fredoka,sans-serif;font-size:1.65rem;font-weight:700;color:#3B2A20;">'
            'Laporan Pengamatan Spesimen</div>',
            unsafe_allow_html=True,
        )
    with hr:
        st.markdown(
            '<div style="text-align:right;margin-top:8px;">'
            '<span class="b-pill-top" style="margin:0;"><span class="ms-icon">check_circle</span> Sesuai Modul IPAS</span>'
            '</div>',
            unsafe_allow_html=True,
        )

    left_col, right_col = st.columns([1.05, 1.35], gap="large")

    # ---- Kolom Kiri: Foto Spesimen + Mode Lihat Seperti Komputer + Analisis Komputer
    with left_col:
        with st.container(border=True):
            view_mode = st.radio(
                "Tampilan gambar",
                ["Foto Asli", "Batas Daun", "Lihat Seperti Komputer"],
                horizontal=True,
                key=f"view_{r['id']}",
                label_visibility="collapsed",
            )
            if view_mode == "Foto Asli":
                st.image(r["img"], channels="BGR", use_container_width=True)
                st.caption("Foto Spesimen Asli")
            elif view_mode == "Batas Daun":
                st.image(r["contour_img"], channels="BGR", use_container_width=True)
                st.caption("Garis hijau: batas daun yang ditemukan komputer.")
            else:
                st.image(r["ridge_img"], channels="BGR", use_container_width=True)
                st.caption("Merah: garis yang dianggap komputer sebagai tulang daun.")

        st.markdown("### :material/looks_one: Tebakanmu dulu!")
        guess = st.radio(
            "Menurutmu, tulang daun ini berbentuk…",
            tulang_opts,
            index=None,
            horizontal=True,
            key=f"guess_{r['id']}",
            format_func=lambda x: x.capitalize(),
        )

        if not guess:
            st.markdown(
                '<div class="r-ai-box">'
                '<span class="r-ai-icon"><span class="ms-icon">psychology</span></span>'
                '<div>'
                '<div style="font-weight:800;color:#8A3E00;font-size:.9rem;">Tebak Dulu Sebelum Membuka Hasil</div>'
                '<div style="font-size:.84rem;color:#5C5346;margin-top:2px;">'
                'Pilih tebakan tulang daun di atas untuk membuka hasil analisis komputer!</div>'
                '</div></div>',
                unsafe_allow_html=True,
            )
        else:
            if r["tulang"] in tulang_opts:
                if guess == r["tulang"]:
                    msg_ai = f"Tebakanmu <b>sama</b> dengan petunjuk komputer: tulang <b>{guess}</b>. Apa buktinya di daun aslimu?"
                else:
                    msg_ai = f"Tebakanmu <b>{guess}</b>, sedangkan komputer menunjuk <b>{r['tulang']}</b>. Cek lagi daun aslimu — komputer juga bisa keliru!"
            else:
                msg_ai = "Komputer belum yakin dengan tulang daunnya. Ini kesempatanmu menjadi peneliti: amati sendiri!"
            st.markdown(
                f'<div class="r-ai-box">'
                f'<span class="r-ai-icon"><span class="ms-icon">psychology</span></span>'
                f'<div>'
                f'<div style="font-weight:800;color:#8A3E00;font-size:.9rem;">Analisis Komputer ({r["conf"]})</div>'
                f'<div style="font-size:.84rem;color:#5C5346;margin-top:2px;">{msg_ai}</div>'
                f'<div style="font-size:.8rem;color:#6B6455;margin-top:6px;"><b>Pertanyaan pemandu:</b> {pertanyaan[r["tulang"]]}</div>'
                f'</div></div>',
                unsafe_allow_html=True,
            )

    # ---- Kolom Kanan: 3 Kartu Ciri Pengamatan + Varietas + Kesimpulan + Aksi
    with right_col:
        if not guess:
            with st.container(border=True):
                st.info("Pilih tebakanmu pada kolom di sebelah kiri untuk membuka 3 ciri pengamatan daun.", icon=":material/lock_open:")
            return

        m = r["metrics"]
        # Ciri 01: Bentuk & Tepi
        with st.container(border=True):
            st.markdown(
                f'<div class="r-trait-row">'
                f'<span class="r-trait-icon"><span class="ms-icon">eco</span></span>'
                f'<div class="r-trait-body">'
                f'<div class="r-trait-kicker">Ciri Pengamatan 01</div>'
                f'<div class="r-trait-title">Bentuk Daun: {r["bentuk"].capitalize()}</div>'
                f'<div class="r-trait-desc">Tepi daun teramati <b>{r["tepi"]}</b> dengan rasio panjang-lebar {m["rasio_panjang_lebar"]} : 1.</div>'
                f'</div>'
                f'<div class="r-mini-pills">'
                f'<div class="r-mini-box"><span class="ms-icon" style="color:#2E7D32">straighten</span><div class="r-mini-lbl">{m["rasio_panjang_lebar"]} : 1</div></div>'
                f'<div class="r-mini-box"><span class="ms-icon" style="color:#2E7D32">check_circle</span><div class="r-mini-lbl">{r["tepi"].capitalize()}</div></div>'
                f'</div></div>',
                unsafe_allow_html=True,
            )

        # Ciri 02: Kehijauan
        hijau_pct = int(round(r["hijau"] * 100))
        hijau_status = "Tinggi" if hijau_pct >= 70 else ("Sedang" if hijau_pct >= 40 else "Rendah")
        with st.container(border=True):
            st.markdown(
                f'<div class="r-trait-row">'
                f'<span class="r-trait-icon"><span class="ms-icon">palette</span></span>'
                f'<div class="r-trait-body">'
                f'<div class="r-trait-kicker">Ciri Pengamatan 02</div>'
                f'<div class="r-trait-title">Kehijauan Daun: {hijau_pct}%</div>'
                f'<div class="r-trait-desc">Persentase area hijau menurut kamera (dipengaruhi pencahayaan &amp; kamera, bukan ukuran klorofil).</div>'
                f'</div>'
                f'<div class="r-mini-pills">'
                f'<div class="r-mini-box"><span class="ms-icon" style="color:#2E7D32">water_drop</span><div class="r-mini-lbl">{hijau_pct}%</div></div>'
                f'<div class="r-mini-box"><span class="ms-icon" style="color:#E69A28">wb_sunny</span><div class="r-mini-lbl">{hijau_status}</div></div>'
                f'</div></div>',
                unsafe_allow_html=True,
            )

        # Ciri 03: Tulang Daun
        tulang_desc = tulang_info.get(r["tulang"], "Amati langsung pola tulang daun pada spesimen aslimu.")
        with st.container(border=True):
            st.markdown(
                f'<div class="r-trait-row">'
                f'<span class="r-trait-icon"><span class="ms-icon">account_tree</span></span>'
                f'<div class="r-trait-body">'
                f'<div class="r-trait-kicker">Ciri Pengamatan 03</div>'
                f'<div class="r-trait-title">Susunan Tulang Daun: {r["tulang"].capitalize()}</div>'
                f'<div class="r-trait-desc">{tulang_desc}</div>'
                f'</div>'
                f'<div class="r-mini-pills">'
                f'<div class="r-mini-box"><span class="ms-icon" style="color:#2E7D32">park</span><div class="r-mini-lbl">{r["tulang"].capitalize()}</div></div>'
                f'<div class="r-mini-box"><span class="ms-icon" style="color:#2E7D32">verified</span><div class="r-mini-lbl">{r["conf"]}</div></div>'
                f'</div></div>',
                unsafe_allow_html=True,
            )

        # Prediksi varietas (eksperimen)
        with st.container(border=True):
            if variety_info is not None:
                variety, confidence = variety_info
                st.markdown(
                    f'<div style="font-size:.78rem;font-weight:800;color:#6B6455;">PREDIKSI VARIETAS (EKSPERIMEN)</div>'
                    f'<div style="font-family:Fredoka,sans-serif;font-size:1.1rem;font-weight:700;color:#3B2A20;">'
                    f'Kandidat paling mirip: {variety} ({confidence:.1%})</div>',
                    unsafe_allow_html=True,
                )
                st.caption("Model hanya mengenali 10 kelas dalam dataset; hasil ini bukan identifikasi botani.")
            else:
                st.info("Model varietas belum dilatih. Jalankan `python data.py` untuk melatihnya.")

        # Kesimpulan & Tombol Aksi
        note = st.text_area(
            "Kesimpulanku (apa buktinya?)",
            placeholder="Contoh: Tepinya rata karena tidak bergerigi, dan tulang daunnya menyirip.",
            key=f"note_{r['id']}",
            height=80,
        )
        saved = any(e["id"] == r["id"] for e in book)
        b1, b2 = st.columns(2, gap="medium")
        with b1:
            st.button(
                "Bandingkan dengan Daun Lain",
                icon=":material/balance:",
                use_container_width=True,
                on_click=on_go_compare,
            )
        with b2:
            if st.button(
                "Tersimpan di Buku Koleksi" if saved else "Simpan ke Buku Koleksi",
                icon=":material/check_circle:" if saved else ":material/bookmark_add:",
                type="primary",
                disabled=saved,
                use_container_width=True,
            ):
                thumb = cv2.resize(r["img"], (320, int(320 * r["img"].shape[0] / r["img"].shape[1])))
                _, buf = cv2.imencode(".jpg", thumb, [cv2.IMWRITE_JPEG_QUALITY, 80])
                entry = {
                    "id": r["id"],
                    "waktu": datetime.now().strftime("%d/%m/%Y %H:%M"),
                    "foto": buf.tobytes(),
                    "tulang": r["tulang"],
                    "tepi": r["tepi"],
                    "bentuk": r["bentuk"],
                    "keyakinan": r["conf"],
                    "hijau": round(float(r["hijau"]), 2),
                    "tebakan": guess,
                    "kesimpulan": note.strip(),
                }
                on_save_entry(entry)

        if new_badges:
            badges_str = ", ".join(f"**{b}**" for b in new_badges)
            st.success(f"Selamat! Kamu meraih lencana baru: {badges_str}", icon=":material/military_tech:")

        with st.expander("Detail teknis (untuk guru)"):
            st.json(r["metrics"])
