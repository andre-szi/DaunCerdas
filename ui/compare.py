"""Tampilan halaman Bandingkan Dua Daun."""
from datetime import datetime
import streamlit as st


def _trait_card(icon_name, title, same_label, is_same, val_a, val_b):
    pill_cls = "cmp-same-pill" if is_same else "cmp-diff-pill"
    with st.container(border=True):
        st.markdown(
            f'<div class="cmp-card-hdr">'
            f'<span class="cmp-card-title"><span class="ms-icon" style="color:#2E7D32">{icon_name}</span> {title}</span>'
            f'<span class="{pill_cls}">{same_label}</span>'
            f'</div>'
            f'<div class="cmp-cols">'
            f'<div class="cmp-box"><div class="cmp-box-lbl">Sampel A</div><div class="cmp-box-val">{val_a}</div></div>'
            f'<div class="cmp-box"><div class="cmp-box-lbl">Sampel B</div><div class="cmp-box-val">{val_b}</div></div>'
            f'</div>',
            unsafe_allow_html=True,
        )


def render_compare(book, on_save_compare, on_go_camera):
    hl, hr = st.columns([2.2, 1])
    with hl:
        st.markdown(
            '<div style="font-family:Fredoka,sans-serif;font-size:1.65rem;font-weight:700;color:#3B2A20;">Bandingkan Daun</div>',
            unsafe_allow_html=True,
        )
    with hr:
        st.markdown(
            f'<div style="text-align:right;margin-top:6px;">'
            f'<span class="b-num-pill" style="padding:5px 12px;"><span class="ms-icon">science</span> '
            f'{"2 Spesimen Aktif" if len(book) >= 2 else f"{len(book)} Spesimen"}</span></div>',
            unsafe_allow_html=True,
        )

    # ---- Banner Si Dauni bertanya
    with st.container(border=True):
        st.markdown(
            '<div style="display:flex;align-items:center;gap:14px;">'
            '<div class="m-guide-avatar"><span class="ms-icon">eco</span></div>'
            '<div>'
            '<span class="b-pill-top" style="margin-bottom:4px;">Si Dauni bertanya:</span>'
            '<div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.05rem;color:#3B2A20;">'
            '“Apa yang sama dan apa yang beda dari kedua daun ini? Ayo selidiki!”</div>'
            '</div></div>',
            unsafe_allow_html=True,
        )

    if len(book) < 2:
        st.info("Simpan minimal 2 daun di **Buku Saya** terlebih dahulu untuk membandingkan.", icon=":material/info:")
        st.button("Pindai Daun Baru", icon=":material/photo_camera:", type="primary", on_click=on_go_camera)
        return

    labels = {e["id"]: f"Daun #{i + 1} · {e['tulang'].capitalize()} ({e['waktu']})" for i, e in enumerate(book)}
    ca, cb = st.columns(2, gap="medium")
    with ca:
        ia = st.selectbox("Sampel A", list(labels), format_func=labels.get, index=0)
    with cb:
        ib = st.selectbox("Sampel B", list(labels), format_func=labels.get, index=1)

    A = next(e for e in book if e["id"] == ia)
    B = next(e for e in book if e["id"] == ib)

    # ---- Kartu Sampel A & B
    sa, sb = st.columns(2, gap="medium")
    for col, tag, entry in [(sa, "Sampel A", A), (sb, "Sampel B", B)]:
        with col:
            with st.container(border=True):
                st.markdown(f'<span class="b-num-pill">{tag}</span>', unsafe_allow_html=True)
                st.write("")
                st.image(entry["foto"], use_container_width=True)
                desc = entry.get("kesimpulan") or f"Tepi {entry['tepi']} · Tebakanmu: {entry['tebakan']}"
                st.markdown(
                    f'<div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.08rem;color:#3B2A20;margin-top:4px;">'
                    f'{tag}: {entry["bentuk"].capitalize()} ({entry["tulang"].capitalize()})</div>'
                    f'<div style="font-size:.82rem;color:#5C5346;margin:4px 0 8px;">{desc}</div>'
                    f'<div style="display:flex;gap:6px;flex-wrap:wrap;">'
                    f'<span class="b-ok-pill">{entry["tulang"].capitalize()}</span>'
                    f'<span class="b-num-pill">Tepi {entry["tepi"]}</span>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

    # ---- Tabel Ciri-Ciri Ilmiah (2x2)
    st.markdown(
        '<div class="m-sec-hdr">'
        '<span class="m-sec-title"><span class="ms-icon" style="color:#2E7D32">assignment</span> Tabel Ciri-Ciri Ilmiah</span>'
        '<span class="m-sec-count">4 Pengamatan Utama</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    ha, hb = int(round(float(A.get("hijau", 0)) * 100)), int(round(float(B.get("hijau", 0)) * 100))
    green_same = abs(ha - hb) <= 15
    green_lbl = "Sama-sama Hijau!" if (ha >= 50 and hb >= 50) else ("Mirip" if green_same else "Berbeda!")

    r1c1, r1c2 = st.columns(2, gap="medium")
    with r1c1:
        same_shape = A["bentuk"] == B["bentuk"]
        _trait_card("eco", "1) Bentuk Daun", "Sama!" if same_shape else "Berbeda!", same_shape, A["bentuk"].capitalize(), B["bentuk"].capitalize())
    with r1c2:
        same_tulang = A["tulang"] == B["tulang"]
        _trait_card("account_tree", "2) Susunan Tulang", "Sama!" if same_tulang else "Berbeda!", same_tulang, A["tulang"].capitalize(), B["tulang"].capitalize())

    r2c1, r2c2 = st.columns(2, gap="medium")
    with r2c1:
        _trait_card("palette", "3) Kehijauan Daun", green_lbl, green_same, f"Hijau {ha}%", f"Hijau {hb}%")
    with r2c2:
        same_tepi = A["tepi"] == B["tepi"]
        _trait_card("content_cut", "4) Tepi Daun", "Sama!" if same_tepi else "Berbeda!", same_tepi, A["tepi"].capitalize(), B["tepi"].capitalize())

    # ---- Penalaran & Tombol Aksi
    st.markdown("**Penalaran & Kesimpulan**")
    q1 = st.text_area("Ciri apa yang membuat kedua daun berbeda?", key="cmp1", height=75)
    q2 = st.text_area("Bukti mana yang mendukung pengelompokanmu?", key="cmp2", height=75)

    b1, b2 = st.columns(2, gap="medium")
    with b1:
        if st.button("Simpan Lembar Perbandingan", icon=":material/edit_note:", type="primary", disabled=ia == ib, use_container_width=True):
            row = {
                "waktu": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "daun_a": labels[ia],
                "daun_b": labels[ib],
                "ciri_pembeda": q1.strip(),
                "bukti": q2.strip(),
            }
            on_save_compare(row)
            st.success("Tersimpan di lembar observasi.", icon=":material/check_circle:")
        if ia == ib:
            st.caption("Pilih dua daun yang berbeda untuk menyimpan perbandingan.")
    with b2:
        st.button("Tambah / Pindai Daun Baru", icon=":material/add_circle:", use_container_width=True, on_click=on_go_camera)
