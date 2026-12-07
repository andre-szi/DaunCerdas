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

import leaf_cv
import leaf_variety

st.set_page_config(page_title="DaunCerdas", page_icon="🍃", layout="centered")

TEACHER_PIN = os.environ.get("DAUN_PIN", "1234")
PAGES = ["🧭 Jelajah", "📷 Kamera", "🔍 Hasil", "⚖️ Bandingkan", "🏆 Misi", "📖 Buku Saya", "🧑‍🏫 Mode Guru"]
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

# ------------------------------------------------------------------ gaya
st.markdown("""
<style>
.block-container {max-width: 760px; padding-top: 1.2rem;}
.hero {background: linear-gradient(135deg,#e8f7e4,#fff6e0); border-radius: 20px; padding: 18px 22px; margin-bottom: 12px;}
.hero h2 {margin: 0 0 4px 0; color:#1b5e20;}
.dauni {font-size: 64px; line-height: 1;}
.card {border: 1.5px solid #cfe8cb; border-radius: 16px; padding: 12px 16px; background: rgba(76,175,80,.06); margin-bottom: 8px;}
.badge {display:inline-block; padding: 2px 10px; border-radius: 999px; font-size: .8rem; font-weight: 600;}
.b-yakin {background:#c8e6c9; color:#1b5e20;} .b-cukup {background:#fff3c4; color:#7a5b00;} .b-belum {background:#ffd9d4; color:#8a1c10;}
.note {font-size:.85rem; opacity:.8;}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------ state
ss = st.session_state
ss.setdefault("page", PAGES[0])
ss.setdefault("book", [])          # koleksi "Buku Saya" (hanya di memori sesi)
ss.setdefault("current", None)     # hasil analisis terakhir
ss.setdefault("compare_notes", []) # lembar perbandingan
ss.setdefault("teacher_ok", False)
ss.setdefault("scan_count", 0)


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
        r["id"] = f"{time.time():.0f}-{ss.scan_count}"
        ss.current = r
    ss.page = "🔍 Hasil"


# ------------------------------------------------------------------ sidebar
with st.sidebar:
    st.markdown("## 🍃 DaunCerdas")
    st.caption("IPAS Kelas 3 & 4 · Kurikulum Merdeka")
    st.radio("Menu", PAGES, key="page", label_visibility="collapsed")
    st.divider()
    st.caption("🔒 Tanpa akun. Foto dan catatan hanya disimpan di memori sesi ini dan hilang saat halaman ditutup/dimuat ulang.")

page = ss.page

# ================================================================== JELAJAH
if page == PAGES[0]:
    n = len(ss.book)
    level = 1 + n // 3
    st.markdown(f"""
<div class="hero">
  <div style="display:flex;gap:18px;align-items:center">
    <div class="dauni">🍃</div>
    <div>
      <h2>Halo, Peneliti Cilik!</h2>
      <div>Misi hari ini: <b>Amati tulang daun di taman sekolah!</b></div>
      <div class="note">“Ayo cari daun di sekitarmu dan amati bersama Si Dauni!”</div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Tingkat", f"Penjelajah {level}")
    c2.metric("Daun tersimpan", n)
    c3.metric("Foto dipindai", ss.scan_count)
    st.button("📷  Mulai Memindai Daun", type="primary", use_container_width=True, on_click=go, args=(PAGES[1],))

    st.markdown("#### Cara belajar dengan DaunCerdas")
    st.markdown("""
1. **Amati** daun aslinya dulu: bentuk, tepi, dan tulangnya.
2. **Foto** daun di atas kertas putih, cahaya cukup.
3. **Tebak** dulu ciri tulang daunnya, baru lihat hasil komputer.
4. **Bandingkan** dua daun dan tulis alasanmu berdasarkan bukti.
5. **Diskusikan** bersama guru. Komputer bisa salah!
""")
    st.info("Komputer hanya memberi **petunjuk**. Kamu dan gurumu yang memutuskan dengan mengamati daun aslinya.")

# ================================================================== KAMERA
elif page == PAGES[1]:
    st.subheader("📷 Pemindai Daun")
    st.markdown("""
**Tips foto yang bagus:** letakkan **satu daun** di tengah · alasi **kertas putih/meja polos** ·
cahaya cukup, hindari bayangan · seluruh daun terlihat, tidak terpotong.""")
    tab_cam, tab_up = st.tabs(["Kamera", "Galeri / Unggah"])
    with tab_cam:
        shot = st.camera_input("Arahkan kamera ke daun", label_visibility="collapsed")
        if shot is not None:
            st.button("🔬 Analisis Daun Ini", type="primary", key="btn_cam",
                      on_click=run_analysis, args=(shot.getvalue(),))
    with tab_up:
        up = st.file_uploader("Pilih foto daun", type=["jpg", "jpeg", "png"])
        if up is not None:
            st.image(up, use_container_width=True)
            st.button("🔬 Analisis Daun Ini", type="primary", key="btn_up",
                      on_click=run_analysis, args=(up.getvalue(),))

# ================================================================== HASIL
elif page == PAGES[2]:
    st.subheader("🔍 Hasil Pengamatan")
    r = ss.current
    if not r:
        st.info("Belum ada foto yang dianalisis.")
        st.button("Ke Kamera", on_click=go, args=(PAGES[1],))
        st.stop()

    for msg in r.get("issues", []):
        (st.error if not r["ok"] else st.warning)(msg)
    if not r["ok"]:
        st.button("📷 Foto Ulang", type="primary", on_click=go, args=(PAGES[1],))
        st.stop()

    t1, t2, t3 = st.tabs(["Fotoku", "Batas daun", "👁️ Lihat Seperti Komputer"])
    t1.image(r["img"], channels="BGR", use_container_width=True)
    t2.image(r["contour_img"], channels="BGR", use_container_width=True,
             caption="Garis hijau: batas daun yang ditemukan komputer.")
    t3.image(r["ridge_img"], channels="BGR", use_container_width=True,
             caption="Merah: garis-garis yang dianggap komputer sebagai tulang daun. Cocokkah dengan daun aslimu?")

    st.markdown("### 1️⃣ Tebakanmu dulu!")
    guess = st.radio("Menurutmu, tulang daun ini berbentuk…", TULANG_OPTS, index=None, horizontal=True,
                     key=f"guess_{r['id']}",
                     format_func=lambda x: x.capitalize())
    if not guess:
        st.caption("Pilih tebakanmu untuk membuka hasil komputer.")
        st.stop()

    st.markdown("### 2️⃣ Menurut komputer")
    c1, c2, c3 = st.columns(3)
    for col, title, val, conf in [
        (c1, "Tulang daun", r["tulang"], r["conf"]),
        (c2, "Tepi daun", r["tepi"], None),
        (c3, "Bentuk helaian", r["bentuk"], None),
    ]:
        col.markdown(f'<div class="card"><div class="note">{title}</div><b>{val.capitalize()}</b>'
                     f'{"<br>" + badge(conf) if conf else ""}</div>', unsafe_allow_html=True)

    st.markdown("### Prediksi varietas (eksperimen)")
    if VARIETY_MODEL_PATH.is_file():
        variety_model, variety_classes, variety_transform = load_variety_model(
            str(VARIETY_MODEL_PATH)
        )
        variety, confidence = leaf_variety.predict(
            r["img"], variety_model, variety_classes, variety_transform
        )
        st.write(f"Kandidat paling mirip: **{variety}** ({confidence:.1%})")
        st.caption(
            "Model hanya mengenali 10 kelas dalam dataset. Daun di luar kelas tersebut "
            "tetap akan dipasangkan ke salah satu kelas; hasil ini bukan identifikasi botani."
        )
    else:
        st.info("Model belum dilatih. Jalankan `python data.py` untuk mengunduh dataset dan melatihnya.")

    if r["tulang"] in TULANG_OPTS:
        if guess == r["tulang"]:
            st.success(f"Tebakanmu **sama** dengan petunjuk komputer: tulang {guess}. Apa buktinya di daun aslimu?")
        else:
            st.warning(f"Tebakanmu **{guess}**, komputer menunjuk **{r['tulang']}**. Cek lagi daun aslimu. "
                       "Siapa yang benar? Komputer juga bisa keliru!")
        st.caption(f"ℹ️ {r['tulang'].capitalize()}: {TULANG_INFO[r['tulang']]}")
    else:
        st.info("Komputer belum yakin dengan tulang daunnya. Ini kesempatanmu menjadi peneliti: amati sendiri!")

    if r["conf"] == "Belum yakin":
        st.warning("Komputer **belum yakin**. Coba foto ulang atau tanyakan pada gurumu.")
    st.markdown(f"**Pertanyaan pemandu:** {PERTANYAAN[r['tulang']]}")
    st.caption(f"Kehijauan daun menurut kamera: {r['hijau']*100:.0f}% (dipengaruhi cahaya & kamera, bukan ukuran klorofil).")

    st.markdown("### 3️⃣ Kesimpulanku")
    note = st.text_area("Apa buktinya? (contoh: “Tepinya rata karena …”)", key=f"note_{r['id']}", height=90)
    c1, c2 = st.columns(2)
    saved = any(e["id"] == r["id"] for e in ss.book)
    if c1.button("📖 Simpan ke Buku Saya", type="primary", disabled=saved, use_container_width=True):
        thumb = cv2.resize(r["img"], (320, int(320 * r["img"].shape[0] / r["img"].shape[1])))
        ok, buf = cv2.imencode(".jpg", thumb, [cv2.IMWRITE_JPEG_QUALITY, 80])
        ss.book.append({
            "id": r["id"], "waktu": datetime.now().strftime("%d/%m/%Y %H:%M"), "foto": buf.tobytes(),
            "tulang": r["tulang"], "tepi": r["tepi"], "bentuk": r["bentuk"], "keyakinan": r["conf"],
            "hijau": round(r["hijau"], 2), "tebakan": guess, "kesimpulan": note.strip(),
        })
        st.rerun()
    if saved:
        c1.success("Tersimpan ✔")
    c2.button("⚖️ Bandingkan dengan Daun Lain", use_container_width=True, on_click=go, args=(PAGES[3],))

    with st.expander("Detail teknis (untuk guru)"):
        st.json(r["metrics"])

# ================================================================== BANDINGKAN
elif page == PAGES[3]:
    st.subheader("⚖️ Bandingkan Dua Daun")
    book = ss.book
    if len(book) < 2:
        st.info("Simpan minimal 2 daun di **Buku Saya** dulu.")
        st.stop()
    labels = {e["id"]: f"Daun #{i+1} · {e['waktu']}" for i, e in enumerate(book)}
    ca, cb = st.columns(2)
    ia = ca.selectbox("Daun A", list(labels), format_func=labels.get, index=0)
    ib = cb.selectbox("Daun B", list(labels), format_func=labels.get, index=1)
    A = next(e for e in book if e["id"] == ia)
    B = next(e for e in book if e["id"] == ib)
    ca.image(A["foto"], use_container_width=True)
    cb.image(B["foto"], use_container_width=True)
    rows = []
    for lab, k in [("Tulang daun", "tulang"), ("Tepi", "tepi"), ("Bentuk", "bentuk")]:
        rows.append({"Ciri": lab, "Daun A": A[k], "Daun B": B[k], "": "✅ sama" if A[k] == B[k] else "↔️ beda"})
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
    st.markdown("**Penalaran**")
    q1 = st.text_area("Ciri apa yang membuat kedua daun berbeda?", key="cmp1", height=80)
    q2 = st.text_area("Bukti mana yang mendukung pengelompokanmu?", key="cmp2", height=80)
    if st.button("💾 Simpan lembar perbandingan", type="primary", disabled=ia == ib):
        ss.compare_notes.append({"waktu": datetime.now().strftime("%d/%m/%Y %H:%M"), "daun_a": labels[ia],
                                 "daun_b": labels[ib], "ciri_pembeda": q1.strip(), "bukti": q2.strip()})
        st.success("Tersimpan di lembar observasi.")
    if ia == ib:
        st.caption("Pilih dua daun yang berbeda.")

# ================================================================== MISI
elif page == PAGES[4]:
    st.subheader("🏆 Misi Detektif Daun")
    st.caption("Misi diperiksa dari ciri visual yang dapat diamati, bukan dari klaim ilmiah yang tidak tervalidasi.")
    book = ss.book
    MISI = [
        ("Detektif Tulang Menyirip", "Kumpulkan 2 daun bertulang menyirip.", 2,
         lambda e: e["tulang"] == "menyirip", "Pakar Tulang Daun"),
        ("Pemburu Tepi Bergerigi", "Temukan 1 daun dengan tepi bergerigi.", 1,
         lambda e: e["tepi"] == "bergerigi", "Mata Tajam"),
        ("Si Daun Ramping", "Temukan 1 daun berbentuk lanset atau memanjang.", 1,
         lambda e: e["bentuk"].startswith(("lanset", "memanjang")), "Detektif Bentuk"),
        ("Tulang Sejajar", "Temukan 1 daun bertulang sejajar (misalnya daun pisang atau jagung).", 1,
         lambda e: e["tulang"] == "sejajar", "Penjelajah Rumput"),
        ("Daun Paling Hijau (menurut kamera)", "Temukan daun dengan kehijauan di atas 80% pada fotonya.", 1,
         lambda e: e["hijau"] >= 0.8, "Mata Elang Warna"),
    ]
    for judul, desk, target, pred, lencana in MISI:
        n = min(sum(1 for e in book if pred(e)), target)
        st.markdown(f'<div class="card"><b>{judul}</b> {"✅" if n >= target else ""}<br>'
                    f'<span class="note">{desk}</span><br>🎖️ Lencana: {lencana}</div>', unsafe_allow_html=True)
        st.progress(n / target, text=f"{n}/{target}")
    st.button("📷 Cari Daun", on_click=go, args=(PAGES[1],))

# ================================================================== BUKU SAYA
elif page == PAGES[5]:
    st.subheader("📖 Buku Koleksi Daunku")
    book = ss.book
    if not book:
        st.info("Belum ada daun tersimpan.")
        st.stop()
    st.caption(f"Kamu sudah mengoleksi {len(book)} daun.")
    filt = st.radio("Tulang daun", ["Semua"] + TULANG_OPTS + ["belum dapat ditentukan"], horizontal=True)
    items = [e for e in book if filt == "Semua" or e["tulang"] == filt]
    cols = st.columns(2)
    for i, e in enumerate(items):
        with cols[i % 2]:
            st.image(e["foto"], use_container_width=True)
            st.markdown(f"**Tulang {e['tulang']}** · tepi {e['tepi']}  \n{e['bentuk']}  \n"
                        f"<span class='note'>{e['waktu']} · tebakanmu: {e['tebakan']}</span>", unsafe_allow_html=True)
            if e["kesimpulan"]:
                st.caption(f"📝 {e['kesimpulan']}")
            if st.button("🗑️ Hapus", key=f"del_{e['id']}"):
                ss.book = [x for x in ss.book if x["id"] != e["id"]]
                st.rerun()
    st.divider()
    if st.checkbox("Saya ingin menghapus SEMUA data koleksi"):
        if st.button("Hapus semua", type="primary"):
            ss.book, ss.compare_notes, ss.current = [], [], None
            st.rerun()

# ================================================================== MODE GURU
elif page == PAGES[6]:
    st.subheader("🧑‍🏫 Mode Guru & Fasilitator")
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

    if st.button("Keluar Mode Guru"):
        ss.teacher_ok = False
        st.rerun()
    st.caption("IPAS Kelas IV · Fase B · Bab: Tumbuhan Sumber Kehidupan (Struktur Daun)")

    tab1, tab2, tab3 = st.tabs(["Panduan Diskusi", "Lembar Observasi", "LKPD"])
    with tab1:
        st.markdown("**Pertanyaan pemantik**")
        st.markdown("1. Mengapa daun singkong dan daun mangga bentuk tulangnya berbeda?\n"
                    "2. Apa fungsi tulang daun bagi tanaman menurut pengamatan kalian di kebun sekolah?\n"
                    "3. Bagaimana air dari akar bisa sampai ke ujung daun yang paling tinggi?")
        st.markdown("**Diferensiasi pembelajaran**")
        st.markdown("- Siswa yang butuh bimbingan membaca: bacakan petunjuk bersama atau berpasangan.\n"
                    "- Siswa yang cepat: tantang membandingkan 3 daun dan mengelompokkannya.\n"
                    "- Jika hasil komputer berbeda dari pengamatan siswa: jadikan bahan diskusi, bukan kesalahan siswa.")
        st.warning("Hasil komputer adalah heuristik prototipe. Luruskan bila tidak sesuai pengamatan atau materi.")
    with tab2:
        if ss.book:
            df = pd.DataFrame([{k: v for k, v in e.items() if k not in ("foto", "id")} for e in ss.book])
            st.dataframe(df, hide_index=True, use_container_width=True)
            st.download_button("⬇️ Unduh CSV (tanpa foto)", df.to_csv(index=False).encode("utf-8"),
                               "observasi_daun.csv", "text/csv")
            agree = sum(1 for e in ss.book if e["tebakan"] == e["tulang"])
            st.caption(f"Tebakan siswa sama dengan petunjuk komputer: {agree}/{len(ss.book)} (hanya gambaran sesi ini).")
        else:
            st.info("Belum ada data observasi pada sesi ini.")
        if ss.compare_notes:
            st.markdown("**Lembar perbandingan**")
            st.dataframe(pd.DataFrame(ss.compare_notes), hide_index=True, use_container_width=True)
    with tab3:
        lkpd = """LKPD - STRUKTUR DAUN (IPAS Kelas IV)
Nama: ..............  Kelas: ......  Tanggal: ..........

A. Amati daun aslinya
1. Bentuk daun   : ...........................
2. Tepi daun     : [ ] rata  [ ] bergerigi  [ ] berlekuk
3. Tulang daun   : [ ] menyirip  [ ] menjari  [ ] sejajar

B. Bandingkan dengan DaunCerdas
4. Apakah petunjuk komputer sama dengan pengamatanmu?  [ ] sama  [ ] beda
5. Jika beda, menurutmu siapa yang benar? Apa buktinya? ..........................

C. Bandingkan dua daun
6. Ciri apa yang membuat kedua daun berbeda? ..........................
7. Bukti mana yang mendukung pengelompokanmu? ..........................

D. Refleksi
8. Ciri yang paling mudah diamati: ..........   yang paling sulit: ..........
"""
        st.code(lkpd, language=None)
        st.download_button("⬇️ Unduh LKPD (.txt)", lkpd.encode("utf-8"), "LKPD_struktur_daun.txt")
