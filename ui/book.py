"""Tampilan halaman Buku Koleksi Daunku (gaya Herbarium)."""
import io
import zipfile
from xml.sax.saxutils import escape
import streamlit as st

_GROUPS = [
    ("menyirip", "Tulang Daun Menyirip", "Tulang daun tersusun rapi seperti sirip ikan.", "park", ""),
    ("menjari", "Tulang Daun Menjari", "Bentuknya menyebar seperti jari-jari tangan kita.", "back_hand", "b-sec-icon-amber"),
    ("sejajar", "Tulang Daun Sejajar", "Tulang-tulang daun berjalan lurus sejajar dari pangkal ke ujung.", "view_week", "b-sec-icon-teal"),
    ("belum dapat ditentukan", "Belum Dapat Ditentukan", "Amati lagi daun aslimu untuk memastikan tulang daunnya.", "help", "b-sec-icon-gray"),
]

_CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>"""

_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

_DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"/>"""


def _w_para(text: str, bold: bool = False, size_half_pt: int = 22, space_after: int = 100) -> str:
    b_xml = "<w:b/>" if bold else ""
    return (
        "<w:p><w:pPr><w:spacing w:after=\""
        f"{space_after}\"/></w:pPr><w:r><w:rPr>"
        "<w:rFonts w:ascii=\"Calibri\" w:hAnsi=\"Calibri\"/>"
        f"{b_xml}<w:sz w:val=\"{size_half_pt}\"/><w:szCs w:val=\"{size_half_pt}\"/></w:rPr>"
        f"<w:t xml:space=\"preserve\">{escape(text)}</w:t></w:r></w:p>"
    )


def _build_portfolio_docx(siswa: str, book: list) -> bytes:
    paras = [
        _w_para("PORTOFOLIO HERBARIUM - DAUNCERDAS", bold=True, size_half_pt=30, space_after=80),
        _w_para(f"Kode Siswa: {siswa}   |   Total Koleksi: {len(book)} Daun", size_half_pt=22, space_after=200),
    ]
    for i, e in enumerate(book, start=1):
        paras.append(_w_para(f"Daun #{i:02d} ({e.get('waktu', '-')})", bold=True, size_half_pt=24, space_after=60))
        paras.append(_w_para(f"  - Tulang daun : {e.get('tulang', '-')} (tebakan: {e.get('tebakan', '-')})", space_after=40))
        paras.append(_w_para(f"  - Tepi daun   : {e.get('tepi', '-')}", space_after=40))
        paras.append(_w_para(f"  - Bentuk      : {e.get('bentuk', '-')}", space_after=40))
        if e.get("kesimpulan"):
            paras.append(_w_para(f"  - Kesimpulan  : {e['kesimpulan']}", space_after=140))
        else:
            paras.append(_w_para("", space_after=100))

    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{''.join(paras)}"
        '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr>'
        "</w:body></w:document>"
    )
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", _CONTENT_TYPES)
        zf.writestr("_rels/.rels", _RELS)
        zf.writestr("word/_rels/document.xml.rels", _DOC_RELS)
        zf.writestr("word/document.xml", doc_xml)
    return buf.getvalue()


def render_book(siswa, book, on_delete_entry, on_clear_all, on_go_camera):
    target_herbarium = 8
    total = len(book)
    pct = min(100, int(round(100 * total / target_herbarium)))
    sisa = max(0, target_herbarium - total)
    hint = (
        f"{sisa} daun lagi untuk melengkapi Herbarium!"
        if sisa > 0
        else "Target herbarium tercapai!"
    )

    # ---- Hero Header Herbarium
    with st.container(border=True):
        left, right = st.columns([1.45, 1], gap="medium")
        with left:
            st.markdown(
                f'<div class="b-pill-top"><span class="ms-icon">menu_book</span> Herbarium Siswa · IPAS Kelas 3–4</div>'
                f'<div style="font-family:Fredoka,sans-serif;font-size:1.85rem;font-weight:700;color:#3B2A20;">Buku Koleksi Daunku</div>'
                f'<div style="color:#5C5346;font-size:.95rem;margin-top:4px;">Kamu sudah mengoleksi <b style="color:#2E7D32">{total} daun</b> di kebun sekolah!</div>',
                unsafe_allow_html=True,
            )
        with right:
            st.markdown(
                f'<div class="b-prog-card">'
                f'<div style="display:flex;justify-content:space-between;font-size:.85rem;font-weight:800;margin-bottom:6px;">'
                f'<span style="color:#3B2A20;">Kemajuan Herbarium</span>'
                f'<span style="color:#2E7D32;">{total} / {target_herbarium} Daun</span></div>'
                f'<div class="m-prog-bar"><div class="m-prog-fill" style="width:{pct}%"></div></div>'
                f'<div style="font-size:.76rem;color:#6B6455;margin-top:6px;">{hint}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        if not book:
            st.write("")
            st.info("Belum ada daun tersimpan di koleksimu.", icon=":material/eco:")
            st.button("Mulai Memindai Daun", icon=":material/photo_camera:", type="primary", on_click=on_go_camera)
            return

        st.write("")
        c_search, c_filt = st.columns([1.1, 1.3], gap="medium")
        query = c_search.text_input(
            "Cari daun",
            placeholder="Cari bentuk, tepi, atau catatan...",
            label_visibility="collapsed",
        ).strip().lower()

        counts = {
            "Semua": total,
            "menyirip": sum(1 for e in book if e["tulang"] == "menyirip"),
            "menjari": sum(1 for e in book if e["tulang"] == "menjari"),
            "sejajar": sum(1 for e in book if e["tulang"] == "sejajar"),
            "belum dapat ditentukan": sum(1 for e in book if e["tulang"] == "belum dapat ditentukan"),
        }
        opts = ["Semua", "menyirip", "menjari", "sejajar"]
        if counts["belum dapat ditentukan"] > 0:
            opts.append("belum dapat ditentukan")
        filt = c_filt.radio(
            "Filter",
            opts,
            horizontal=True,
            label_visibility="collapsed",
            format_func=lambda k: f"{'Semua' if k == 'Semua' else k.capitalize()} ({counts[k]})",
        )

    # ---- Indeks asli untuk nomor kartu #01, #02, ...
    index_map = {e["id"]: idx for idx, e in enumerate(book, start=1)}

    def _matches(entry):
        if filt != "Semua" and entry["tulang"] != filt:
            return False
        if not query:
            return True
        hay = " ".join([
            str(entry.get("tulang", "")),
            str(entry.get("tepi", "")),
            str(entry.get("bentuk", "")),
            str(entry.get("tebakan", "")),
            str(entry.get("kesimpulan", "")),
        ]).lower()
        return query in hay

    # ---- Tampilkan kelompok berdasarkan Tulang Daun
    any_shown = False
    for key, title, subtitle, icon_name, icon_cls in _GROUPS:
        if filt != "Semua" and filt != key:
            continue
        group_items = [e for e in book if e["tulang"] == key and _matches(e)]
        if key == "belum dapat ditentukan" and not group_items:
            continue
        if query and not group_items:
            continue
        any_shown = True
        st.markdown(
            f'<div class="b-sec-row">'
            f'<div class="b-sec-left">'
            f'<span class="b-sec-icon {icon_cls}"><span class="ms-icon">{icon_name}</span></span>'
            f'<div>'
            f'<div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.15rem;color:#3B2A20;">{title}</div>'
            f'<div style="font-size:.82rem;color:#6B6455;">{subtitle}</div>'
            f'</div></div>'
            f'<span class="b-count-pill">{len(group_items)} Terkumpul</span>'
            f'</div>',
            unsafe_allow_html=True,
        )

        if not group_items:
            st.caption(f"Belum ada daun {key} tersimpan.")
            continue

        for start in range(0, len(group_items), 3):
            cols = st.columns(3, gap="medium")
            for col, e in zip(cols, group_items[start:start + 3]):
                num = index_map[e["id"]]
                with col:
                    with st.container(border=True):
                        st.markdown(
                            f'<div class="b-card-top">'
                            f'<span class="b-num-pill">#{num:02d}</span>'
                            f'<span class="b-ok-pill"><span class="ms-icon">check_circle</span> Terkumpul</span>'
                            f'</div>',
                            unsafe_allow_html=True,
                        )
                        st.image(e["foto"], use_container_width=True)
                        st.markdown(
                            f'<div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.05rem;color:#3B2A20;margin-top:4px;">'
                            f'{e["bentuk"].capitalize()}</div>'
                            f'<div style="font-size:.82rem;color:#2E7D32;font-weight:700;">'
                            f'{e["tulang"].capitalize()} · Tepi {e["tepi"]}</div>'
                            f'<div style="font-size:.76rem;color:#6B6455;margin-top:2px;">'
                            f'{e["waktu"]} · Tebakanmu: {e["tebakan"]}</div>',
                            unsafe_allow_html=True,
                        )
                        if e.get("kesimpulan"):
                            st.caption(f":material/edit_note: {e['kesimpulan']}")
                        if st.button("Hapus", icon=":material/delete:", key=f"del_{e['id']}", use_container_width=True):
                            on_delete_entry(e["id"])

    if not any_shown:
        st.info("Tidak ada daun yang cocok dengan pencarian/filter saat ini.", icon=":material/search_off:")

    # ---- Banner Portofolio Herbarium
    st.markdown(
        f'<div class="b-portfolio">'
        f'<div class="b-pill-top" style="background:#FFE4CC;color:#8A3E00;">'
        f'<span class="ms-icon">assignment</span> Tugas Kurikulum Merdeka</div>'
        f'<div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:1.25rem;color:#3B2A20;">'
        f'Siap Kumpulkan Portofolio Herbarium?</div>'
        f'<div style="font-size:.88rem;color:#5C5346;margin-top:4px;">'
        f'Unduh ringkasan pengamatan {total} daunmu dalam format Microsoft Word (.docx) untuk dinilai oleh Ibu/Bapak Guru.</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.write("")
    st.download_button(
        "Unduh Lembar Portofolio Word (.docx) untuk Guru",
        _build_portfolio_docx(siswa, book),
        f"Portofolio_Herbarium_{siswa}.docx",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        icon=":material/description:",
        type="primary",
        use_container_width=True,
    )

    with st.expander("Opsi Hapus Semua Koleksi"):
        if st.checkbox("Saya ingin menghapus SEMUA data koleksi"):
            if st.button("Hapus semua", icon=":material/delete_forever:", type="primary"):
                on_clear_all()
