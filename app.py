"""
DaunCerdas - Media pembelajaran IPAS berbasis Computer Vision (prototipe Streamlit).

Jalankan:  streamlit run app.py

Prinsip (selaras dengan proposal):
- Hasil CV = petunjuk visual, bukan keputusan botani. Tidak menyebut nama spesies.
- Siswa menebak dulu, baru melihat hasil komputer, lalu menyusun kesimpulan berbasis bukti.
- Tanpa akun & tanpa server database: data hanya ada di memori sesi browser ini.
"""
import os
import time
from datetime import datetime
from pathlib import Path

import cv2
import pandas as pd
import streamlit as st
import uuid
import db

import leaf_cv
import leaf_variety
from ui.book import render_book
from ui.camera import render_camera_page
from ui.compare import render_compare
from ui.home import render_home
from ui.lkpd import LKPD_TEXT, build_lkpd_docx
from ui.missions import render_missions
from ui.results import render_results
from ui.teacher import render_teacher_dashboard
from ui.theme import apply_theme

st.set_page_config(page_title="DaunCerdas", page_icon=":material/eco:", layout="centered")

TEACHER_PIN = os.environ.get("DAUN_PIN", "1234")
PAGES = [
    ":material/explore: Jelajah",
    ":material/photo_camera: Kamera",
    ":material/search: Hasil",
    ":material/balance: Bandingkan",
    ":material/emoji_events: Misi",
    ":material/menu_book: Buku Saya",
    ":material/school: Mode Guru",
]
TULANG_OPTS = ["menyirip", "menjari", "sejajar"]
VARIETY_MODEL_PATH = Path(__file__).parent / "models" / "leaf_variety_resnet18.pth"


@st.cache_resource
def load_variety_model(model_path):
    return leaf_variety.load_model(model_path)

TULANG_INFO = {
    "menyirip": "Ada satu tulang utama di tengah dengan cabang ke kiri dan kanan, seperti sirip ikan.",
    "menjari": "Beberapa tulang utama keluar dari satu titik di pangkal daun, seperti jari tangan.",
    "sejajar": "Tulang-tulang daun berjalan lurus sejajar dari pangkal ke ujung.",
}
PERTANYAAN = {
    "menyirip": "Apakah kamu bisa menunjuk satu tulang utama dengan cabang di kiri dan kanannya?",
    "menjari": "Berapa tulang utama yang keluar dari pangkal daun? Ke arah mana mereka menyebar?",
    "sejajar": "Apakah tulang-tulang daun ini berjalan lurus dan tidak bercabang?",
    "belum dapat ditentukan": "Komputer belum bisa melihat tulang daunnya. Coba foto lebih dekat dengan cahaya merata, lalu amati sendiri.",
}

apply_theme()

# ------------------------------------------------------------------ state
ss = st.session_state
ss.setdefault("page", PAGES[0])
ss.setdefault("book", [])          # koleksi "Buku Saya" (cache dari database)
ss.setdefault("current", None)     # hasil analisis terakhir
ss.setdefault("compare_notes", []) # lembar perbandingan
ss.setdefault("missions", [])      # progres misi & lencana (cache dari database)
ss.setdefault("new_badges", [])    # notifikasi lencana yang baru diraih
ss.setdefault("teacher_ok", False)
ss.setdefault("scan_count", 0)
ss.setdefault("siswa", st.query_params.get("u", ""))   # BARU: kode siswa ikut di URL
ss.setdefault("loaded_for", None)                      # BARU

# ---- BARU: masuk dengan kode siswa
if not ss.siswa:
    st.markdown("## :material/eco: DaunCerdas")
    kode = st.text_input("Kode siswa (contoh: 4A-budi)", max_chars=40)
    if st.button("Mulai", type="primary") and kode.strip():
        ss.siswa = kode.strip().lower()
        st.query_params["u"] = ss.siswa
        st.rerun()
    st.stop()

# ---- BARU: muat koleksi dari database (sekali per kode siswa)
if ss.loaded_for != ss.siswa:
    ss.book = db.list_book(ss.siswa)
    ss.compare_notes = db.list_compare(ss.siswa)
    ss.missions = db.sync_missions(ss.siswa)
    ss.loaded_for = ss.siswa

def go(page):
    ss.page = page


def badge(conf):
    cls = {"Yakin": "b-yakin", "Cukup yakin": "b-cukup"}.get(conf, "b-belum")
    return f'<span class="badge {cls}">{conf}</span>'


def run_analysis(file_bytes):
    img = leaf_cv.load_image(file_bytes)
    if img is None:
        ss.current = {"ok": False, "issues": ["Berkas bukan gambar yang valid."], "id": time.time()}
    else:
        r = leaf_cv.analyze(img)
        ss.scan_count += 1
        r["id"] = uuid.uuid4().hex
        ss.current = r
    ss.page = PAGES[2]


# ------------------------------------------------------------------ sidebar
with st.sidebar:
    st.markdown("## :material/eco: DaunCerdas")
    st.caption("IPAS Kelas 3 & 4 · Kurikulum Merdeka")
    st.radio("Menu", PAGES, key="page", label_visibility="collapsed")
    st.divider()
    st.caption(f":material/person: Kode siswa: **{ss.siswa}**. Koleksi tersimpan di database dan tetap ada saat halaman dimuat ulang.")

page = ss.page
if page != PAGES[0]:
    st.button("← Kembali ke Beranda", key="back_home", on_click=go, args=(PAGES[0],))
# ================================================================== JELAJAH
if page == PAGES[0]:
    n = len(ss.book)
    level = 1 + n // 3
    render_home(
        saved_count=n,
        scan_count=ss.scan_count,
        level=level,
        on_navigate=go,
        pages={
            "camera": PAGES[1],
            "missions": PAGES[4],
            "book": PAGES[5],
            "teacher": PAGES[6],
        },
    )

# ================================================================== KAMERA
elif page == PAGES[1]:
    render_camera_page(on_analyze=run_analysis)

# ================================================================== HASIL
elif page == PAGES[2]:
    r = ss.current
    variety_info = None
    if r and r.get("ok") and VARIETY_MODEL_PATH.is_file():
        variety_model, variety_classes, variety_transform = load_variety_model(
            str(VARIETY_MODEL_PATH)
        )
        variety_info = leaf_variety.predict(
            r["img"], variety_model, variety_classes, variety_transform
        )

    def _save_leaf(entry):
        prev_done = {m["mission_id"] for m in ss.missions if m["is_completed"]}
        updated_missions = db.add_book(ss.siswa, entry)
        ss.missions = updated_missions
        ss.new_badges = [
            m["badge_name"]
            for m in updated_missions
            if m["is_completed"] and m["mission_id"] not in prev_done
        ]
        ss.book.append(entry)
        st.rerun()

    badges_to_show = list(ss.new_badges)
    ss.new_badges = []
    render_results(
        r=r,
        tulang_opts=TULANG_OPTS,
        tulang_info=TULANG_INFO,
        pertanyaan=PERTANYAAN,
        variety_info=variety_info,
        book=ss.book,
        new_badges=badges_to_show,
        on_save_entry=_save_leaf,
        on_go_camera=lambda: go(PAGES[1]),
        on_go_compare=lambda: go(PAGES[3]),
    )

# ================================================================== BANDINGKAN
elif page == PAGES[3]:
    def _save_cmp(row):
        db.add_compare(ss.siswa, row)
        ss.compare_notes.append(row)

    render_compare(
        book=ss.book,
        on_save_compare=_save_cmp,
        on_go_camera=lambda: go(PAGES[1]),
    )

# ================================================================== MISI
elif page == PAGES[4]:
    missions = db.sync_missions(ss.siswa)
    ss.missions = missions
    level = 1 + len(ss.book) // 3
    render_missions(missions, level=level, on_navigate=go, camera_page=PAGES[1])

# ================================================================== BUKU SAYA
elif page == PAGES[5]:
    ss.missions = db.sync_missions(ss.siswa)

    def _del_entry(entry_id):
        ss.missions = db.delete_book(ss.siswa, entry_id)
        ss.book = [x for x in ss.book if x["id"] != entry_id]
        st.rerun()

    def _clear_entries():
        db.clear_all(ss.siswa)
        ss.missions = db.sync_missions(ss.siswa)
        ss.book, ss.compare_notes, ss.current = [], [], None
        st.rerun()

    render_book(
        siswa=ss.siswa,
        book=ss.book,
        on_delete_entry=_del_entry,
        on_clear_all=_clear_entries,
        on_go_camera=lambda: go(PAGES[1]),
    )
# ================================================================== MODE GURU
elif page == PAGES[6]:
    st.subheader(":material/school: Mode Guru & Fasilitator")
    if not ss.teacher_ok:
        pin = st.text_input("Masukkan PIN", type="password")
        if st.button("Masuk", type="primary"):
            if pin == TEACHER_PIN:
                ss.teacher_ok = True
                st.rerun()
            else:
                st.error("PIN salah.")
        st.caption("PIN bawaan prototipe: 1234. Ubah dengan variabel lingkungan DAUN_PIN.")
        st.stop()

    def _logout_teacher():
        ss.teacher_ok = False
        st.rerun()

    render_teacher_dashboard(
        book_session=ss.book,
        compare_session=ss.compare_notes,
        all_missions=db.list_all_missions(),
        all_book_summary=db.list_all_book_summary(),
        on_logout=_logout_teacher,
    )
