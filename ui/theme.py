"""Tema visual DaunCerdas: hangat, lembut, ramah anak SD."""
import streamlit as st

THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;600;700;800&family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,500,1,0&display=swap');

:root {
  --cream:#FBF6E9; --paper:#FFFDF6; --leaf:#7FAF4F; --leaf-soft:#E3EFCB;
  --leaf-deep:#2F5D34; --ink:#3B2A20; --blush:#F6B5A0; --acorn:#EE8A3A;
  --acorn-deep:#B85E1B; --sun:#F9D56E; --line:#D9E6BF;
}

/* ---------- dasar ---------- */
.stApp, .stApp p, .stApp label, .stApp li, .stApp button, .stApp input, .stApp textarea {
  font-family: 'Nunito', sans-serif;
}
.stApp {
  background:
    radial-gradient(circle at 8% 4%, #EEF5D9 0, transparent 32%),
    radial-gradient(circle at 96% 12%, #FDE7DC 0, transparent 30%),
    radial-gradient(circle at 50% 100%, #F2F7E3 0, transparent 40%),
    var(--cream);
}
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 980px; padding-top: 1.5rem; }
h1, h2, h3, h4 { font-family: 'Fredoka', sans-serif !important; color: var(--leaf-deep); }

/* ---------- sidebar ---------- */
section[data-testid="stSidebar"] { background: var(--leaf-soft); border-right: 3px dashed #BFD79A; }
section[data-testid="stSidebar"] label[data-baseweb="radio"] {
  background: var(--paper); border: 2px solid var(--line); border-radius: 999px;
  padding: 6px 14px; margin-bottom: 6px;
}
section[data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) {
  background: var(--leaf); border-color: var(--leaf-deep);
}
section[data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) p { color: #fff; font-weight: 800; }

/* ---------- tombol ala game ---------- */
div[data-testid="stButton"] > button, div[data-testid="stDownloadButton"] > button {
  border-radius: 18px; border: 2px solid var(--line); background: var(--paper);
  color: var(--leaf-deep); font-weight: 700; box-shadow: 0 4px 0 #CFE0AE;
  transition: transform .1s, box-shadow .1s;
}
div[data-testid="stButton"] > button:hover { transform: translateY(-2px); box-shadow: 0 6px 0 #CFE0AE; border-color: var(--leaf); }
div[data-testid="stButton"] > button:active { transform: translateY(3px); box-shadow: 0 1px 0 #CFE0AE; }
div[data-testid="stButton"] > button[kind="primary"] {
  min-height: 3rem; background: var(--acorn); border-color: var(--acorn-deep);
  color: #fff; box-shadow: 0 5px 0 var(--acorn-deep);
}
div[data-testid="stButton"] > button[kind="primary"]:hover { background: #F29A52; box-shadow: 0 7px 0 var(--acorn-deep); }
div[data-testid="stButton"] > button[kind="primary"]:active { box-shadow: 0 1px 0 var(--acorn-deep); }

/* ---------- tab, metrik, upload, gambar ---------- */
.stTabs [data-baseweb="tab-list"] { gap: 8px; }
.stTabs [data-baseweb="tab"] {
  background: var(--paper); border: 2px solid var(--line); border-radius: 999px; padding: 6px 16px;
}
.stTabs [aria-selected="true"] { background: var(--leaf); border-color: var(--leaf-deep); }
.stTabs [aria-selected="true"] p { color: #fff; font-weight: 800; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }
div[data-testid="stMetric"] {
  background: var(--paper); border: 2px solid var(--line); border-radius: 20px; padding: 10px 16px;
}
section[data-testid="stFileUploaderDropzone"] {
  border: 2.5px dashed var(--leaf); border-radius: 22px; background: var(--paper);
}
div[data-testid="stImage"] img { border-radius: 20px; }
div[data-testid="stAlert"] { border-radius: 18px; }

/* ---------- kelas buatan sendiri (dipakai app.py & home.py) ---------- */
.hero { background: linear-gradient(135deg,#EAF4D3,#FFF1D6); border: 2px solid var(--line);
  border-radius: 28px; padding: 18px 22px; margin-bottom: 12px; box-shadow: 0 5px 0 #DCE8C3; }
.hero h2 { margin: 0 0 4px 0; }
.card { border: 2px solid var(--line); border-radius: 20px; padding: 12px 16px;
  background: var(--paper); margin-bottom: 8px; box-shadow: 0 4px 0 #E1EBCB; }
.note { font-size: .85rem; opacity: .75; }
.badge { display:inline-block; padding: 2px 12px; border-radius: 999px; font-size: .8rem; font-weight: 800; }
.b-yakin { background:#CDE8B5; color:#1f4d23; }
.b-cukup { background:#FFEBB0; color:#7a5b00; }
.b-belum { background:#FFD4C7; color:#8a2c14; }

.home-badge { display:inline-block; padding: 8px 16px; border-radius: 999px;
  background: var(--leaf-soft); color: var(--leaf-deep); font-size: .78rem; font-weight: 800; margin-bottom: 12px; }
.home-title { font-family:'Fredoka',sans-serif; color: var(--leaf-deep); font-size: clamp(2.2rem,5vw,3.2rem); line-height:1.1; }
.home-mission { color: var(--ink); font-size: 1.1rem; margin: .8rem 0 1.2rem; }
.home-quote { border: 2px solid var(--leaf); border-radius: 20px; padding: 1rem;
  background: var(--paper); text-align: center; color: var(--ink); }
.ms-icon {
  font-family: 'Material Symbols Rounded';
  font-weight: normal;
  font-style: normal;
  font-size: 1.15em;
  line-height: 1;
  letter-spacing: normal;
  text-transform: none;
  display: inline-flex;
  align-items: center;
  vertical-align: middle;
  white-space: nowrap;
  word-wrap: normal;
  direction: ltr;
  -webkit-font-smoothing: antialiased;
}
.home-mascot { font-size: 7rem; line-height: 1; text-align: center; color: var(--leaf); }
.home-mascot .ms-icon { font-size: 6.5rem; }
.home-level { display:inline-block; border-radius: 999px; padding: .6rem 1rem; margin-top: 1rem;
  background: var(--sun); color: #6b4a00; font-weight: 800; }
.home-feature { background: var(--paper); border: 2px solid var(--line); border-radius: 24px;
  padding: 1.4rem; box-shadow: 0 5px 0 #E1EBCB; margin-top: 1.7rem; }
.home-muted { color: #6b6455; }


/* kartu menu kecil di beranda */
.mini-icon { font-size: 2.2rem; line-height: 1; margin-bottom: .3rem; }
.mini-title { font-family:'Fredoka',sans-serif; font-weight:600; font-size:1.1rem;
  color: var(--leaf-deep); line-height:1.2; white-space: nowrap; }
.mini-sub { font-size:.85rem; color:#6b6455; margin:.2rem 0 .6rem; }

/* jarak antar bagian */
.home-feature { margin: 1.7rem 0 1.6rem 0; }
.home-quote { margin-bottom: 1.2rem; }

/* tombol kembali */
.st-key-back_home button {
  min-height: 2.2rem; padding: 0 16px; font-size: .9rem;
  background: var(--leaf-soft); border-color: #BFD79A; box-shadow: 0 3px 0 #BFD79A;
}
.st-key-back_home { margin-bottom: .4rem; }

/* ---------- halaman misi ---------- */
.m-hero {
  background: var(--paper); border: 2px solid var(--line); border-radius: 24px;
  padding: 20px 24px; margin-bottom: 18px; box-shadow: 0 5px 0 #E1EBCB;
}
.m-hero-title {
  font-family: 'Fredoka', sans-serif; font-size: 1.85rem; font-weight: 700;
  color: var(--ink); display: inline-flex; align-items: center; gap: 10px; flex-wrap: wrap;
}
.m-lvl-pill {
  display: inline-flex; align-items: center; gap: 4px; padding: 4px 12px;
  border-radius: 999px; background: #FFF2CC; color: #8A5A00;
  font-family: 'Nunito', sans-serif; font-size: .82rem; font-weight: 800;
}
.m-hero-sub { color: #5C5346; font-size: .96rem; margin: 8px 0 14px; }
.m-hero-stats { display: flex; gap: 18px; flex-wrap: wrap; font-size: .9rem; font-weight: 700; }
.m-stat-ok { color: #2E7D32; display: inline-flex; align-items: center; gap: 5px; }
.m-stat-star { color: #C97A16; display: inline-flex; align-items: center; gap: 5px; }
.m-guide-box {
  background: #F4F5EE; border: 1.5px solid #E3E7D7; border-radius: 18px;
  padding: 14px 16px; display: flex; gap: 12px; align-items: center;
}
.m-guide-avatar {
  width: 58px; height: 58px; border-radius: 16px; background: #E3F3D8;
  color: #2E7D32; display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.m-guide-avatar .ms-icon { font-size: 2.1rem; }
.m-sec-hdr {
  display: flex; justify-content: space-between; align-items: baseline;
  margin: 14px 0 10px;
}
.m-sec-title { font-family: 'Fredoka', sans-serif; font-size: 1.25rem; font-weight: 700; color: var(--ink); }
.m-sec-count { font-size: .85rem; font-weight: 700; color: #6B6455; }
.m-card-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.m-pill {
  display: inline-flex; align-items: center; gap: 4px; padding: 3px 10px;
  border-radius: 999px; font-size: .76rem; font-weight: 800;
}
.m-pill-prog { background: #FFF2CC; color: #8A5A00; }
.m-pill-new  { background: #E6F4EA; color: #2E7D32; }
.m-pill-done { background: #2E7D32; color: #FFFFFF; }
.m-icon-sq {
  width: 34px; height: 34px; border-radius: 10px; background: #E9F5E1; color: #2E7D32;
  display: inline-flex; align-items: center; justify-content: center;
}
.m-num { font-size: .78rem; color: #6B6455; font-weight: 700; margin-bottom: 2px; }
.m-title { font-family: 'Fredoka', sans-serif; font-size: 1.12rem; font-weight: 700; color: var(--ink); margin-bottom: 10px; }
.m-prog-box {
  background: #F4F5EE; border-radius: 12px; padding: 10px 12px; margin-bottom: 10px;
}
.m-prog-row { display: flex; justify-content: space-between; font-size: .8rem; font-weight: 700; color: var(--ink); margin-bottom: 6px; }
.m-prog-bar { height: 8px; background: #E0E3D8; border-radius: 999px; overflow: hidden; }
.m-prog-fill { height: 100%; background: #3D8B37; border-radius: 999px; }
.m-reward-box {
  background: #F4F5EE; border-radius: 12px; padding: 9px 12px; margin-bottom: 12px;
  font-size: .8rem; font-weight: 700; color: #6B5320; display: flex; align-items: center; gap: 6px;
}
.m-done-box {
  background: #F7F8F3; border: 1.5px solid #E5E8DC; border-radius: 14px; padding: 14px 12px;
  margin-bottom: 12px; display: flex; align-items: center; gap: 10px;
  font-weight: 700; color: var(--ink); font-size: .9rem;
}
.m-trophy {
  width: 34px; height: 34px; border-radius: 999px; background: #FFF2CC; color: #C97A16;
  display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.m-badge-card {
  background: var(--paper); border: 1.5px solid var(--line); border-radius: 16px;
  padding: 12px 14px; display: flex; align-items: center; gap: 12px;
  box-shadow: 0 3px 0 #E5ECD4; margin-bottom: 8px;
}
.m-badge-icon {
  width: 42px; height: 42px; border-radius: 12px; background: #E9F5E1; color: #2E7D32;
  display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}

/* ---------- halaman buku saya (herbarium) ---------- */
.b-pill-top {
  display: inline-flex; align-items: center; gap: 5px; padding: 4px 12px;
  border-radius: 999px; background: #D9F2C9; color: #1E5A24;
  font-size: .78rem; font-weight: 800; margin-bottom: 8px;
}
.b-prog-card {
  background: #FAF3EB; border: 1.5px solid #EDD9C4; border-radius: 16px;
  padding: 12px 16px;
}
.b-sec-row {
  display: flex; justify-content: space-between; align-items: center;
  margin: 18px 0 10px; gap: 10px;
}
.b-sec-left { display: flex; align-items: center; gap: 10px; }
.b-sec-icon {
  width: 36px; height: 36px; border-radius: 10px; background: #E3F3D8; color: #2E7D32;
  display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.b-sec-icon-amber { background: #FFF2CC; color: #9E6300; }
.b-sec-icon-teal  { background: #E0F2F1; color: #00695C; }
.b-sec-icon-gray  { background: #ECEFE6; color: #5C5346; }
.b-count-pill {
  padding: 4px 12px; border-radius: 999px; font-size: .78rem; font-weight: 800;
  background: #D9F2C9; color: #1E5A24; white-space: nowrap;
}
.b-card-top {
  display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;
}
.b-num-pill {
  padding: 2px 9px; border-radius: 999px; background: #F1F3EC; color: #5C5346;
  font-size: .75rem; font-weight: 800;
}
.b-ok-pill {
  display: inline-flex; align-items: center; gap: 4px; padding: 2px 10px;
  border-radius: 999px; background: #D9F2C9; color: #1E5A24;
  font-size: .75rem; font-weight: 800;
}
.b-portfolio {
  background: linear-gradient(135deg, #FDF2E9, #FAF6EE);
  border: 1.5px solid #EDD9C4; border-radius: 20px; padding: 18px 20px; margin-top: 18px;
}

/* ---------- halaman kamera (panduan memotret) ---------- */
.c-dauni-banner {
  background: #D8F5D0; border: 1.5px solid #A9DF9C; border-radius: 20px;
  padding: 16px 20px; margin: 10px 0 16px; display: flex; align-items: center; gap: 16px;
}
.c-dauni-avatar {
  width: 60px; height: 60px; border-radius: 999px; background: #FFFFFF;
  border: 2px solid #A9DF9C; color: #2E7D32;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.c-dauni-avatar .ms-icon { font-size: 2.2rem; }
.c-step-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.c-step-num {
  width: 28px; height: 28px; border-radius: 999px; background: #1B6E24; color: #FFFFFF;
  font-weight: 800; font-size: .85rem; display: inline-flex; align-items: center; justify-content: center;
}
.c-illus {
  border-radius: 14px; overflow: hidden; margin-bottom: 10px; border: 1px solid #E5E8DC;
  background: #F8FAF3;
}
.c-light-ok {
  background: #D8F5D0; border: 1px solid #A9DF9C; border-radius: 10px;
  padding: 8px 10px; font-size: .78rem; font-weight: 800; color: #1E5A24;
  display: flex; align-items: center; gap: 6px; margin-top: 8px;
}
.c-tips-bar {
  background: #FAF3EB; border: 1.5px solid #EDD9C4; border-radius: 18px;
  padding: 12px 16px; margin: 12px 0; display: flex; align-items: center; gap: 12px;
}
.c-tips-icon {
  width: 34px; height: 34px; border-radius: 999px; background: #FFF2CC; color: #C97A16;
  display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.c-vf-bar {
  display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap;
  margin-bottom: 10px;
}
.c-ready-pill {
  background: #1B6E24; color: #FFFFFF; border-radius: 999px; padding: 9px 18px;
  font-weight: 800; font-size: .88rem; display: inline-flex; align-items: center; gap: 6px;
  margin-top: 8px;
}
.c-quick-list { list-style: none; padding: 0; margin: 8px 0 0; font-size: .84rem; color: #5C5346; }
.c-quick-list li { display: flex; align-items: flex-start; gap: 6px; margin-bottom: 6px; }

/* ---------- halaman hasil pengamatan ---------- */
.r-trait-row { display: flex; align-items: center; gap: 14px; }
.r-trait-icon {
  width: 44px; height: 44px; border-radius: 12px; background: #E9F5E1; color: #2E7D32;
  display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.r-trait-icon .ms-icon { font-size: 1.5rem; }
.r-trait-body { flex: 1; min-width: 0; }
.r-trait-kicker { font-size: .75rem; font-weight: 800; color: #2E7D32; }
.r-trait-title { font-family: 'Fredoka', sans-serif; font-size: 1.08rem; font-weight: 700; color: var(--ink); margin: 2px 0; }
.r-trait-desc { font-size: .82rem; color: #5C5346; line-height: 1.35; }
.r-mini-pills { display: flex; gap: 6px; flex-shrink: 0; }
.r-mini-box {
  background: #F6F7F2; border: 1px solid #E5E8DC; border-radius: 12px;
  padding: 6px 10px; text-align: center; min-width: 64px;
}
.r-mini-lbl { font-size: .72rem; font-weight: 700; color: #5C5346; margin-top: 2px; }
.r-ai-box {
  background: #FAF3EB; border: 1.5px solid #EDD9C4; border-radius: 18px;
  padding: 14px 16px; display: flex; gap: 12px; align-items: flex-start; margin-top: 10px;
}
.r-ai-icon {
  width: 36px; height: 36px; border-radius: 999px; background: #FFE8D1; color: #C25E00;
  display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}

/* ---------- halaman bandingkan daun ---------- */
.cmp-card-hdr {
  display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;
}
.cmp-card-title {
  display: inline-flex; align-items: center; gap: 8px;
  font-family: 'Fredoka', sans-serif; font-weight: 700; font-size: 1.02rem; color: var(--ink);
}
.cmp-diff-pill {
  padding: 3px 10px; border-radius: 999px; font-size: .74rem; font-weight: 800;
  background: #FFE8D6; color: #9E4700;
}
.cmp-same-pill {
  padding: 3px 10px; border-radius: 999px; font-size: .74rem; font-weight: 800;
  background: #D9F2C9; color: #1E5A24;
}
.cmp-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.cmp-box {
  background: #F4F5EE; border-radius: 12px; padding: 9px 11px;
}
.cmp-box-lbl { font-size: .72rem; font-weight: 700; color: #6B6455; margin-bottom: 2px; }
.cmp-box-val { font-size: .88rem; font-weight: 700; color: var(--ink); }

/* ---------- halaman mode guru ---------- */
.g-col-hdr {
  display: flex; align-items: center; gap: 9px; margin-bottom: 10px;
  font-family: 'Fredoka', sans-serif; font-weight: 700; font-size: 1.02rem; color: var(--ink);
}
.g-col-ico {
  width: 30px; height: 30px; border-radius: 999px; background: #D9F2C9; color: #1E5A24;
  display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.g-q-item {
  background: #FAF3EB; border-radius: 12px; padding: 10px 12px; margin-bottom: 8px;
  display: flex; align-items: flex-start; gap: 10px; font-size: .84rem; color: var(--ink);
}
.g-q-num {
  width: 22px; height: 22px; border-radius: 999px; background: #1B6E24; color: #FFFFFF;
  font-size: .75rem; font-weight: 800; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.g-diff-green {
  background: #D8F5D0; border: 1px solid #A9DF9C; border-radius: 12px;
  padding: 10px 12px; margin-bottom: 8px; font-size: .82rem; color: #1E4222;
}
.g-diff-amber {
  background: #FFF6DC; border: 1px solid #F0D999; border-radius: 12px;
  padding: 10px 12px; font-size: .82rem; color: #5C4400;
}
.g-privacy {
  background: #D8F5D0; border: 1.5px solid #A9DF9C; border-radius: 18px;
  padding: 14px 16px; margin-top: 10px; font-size: .82rem; color: #1E4222;
}
</style>
"""


def apply_theme():
    st.markdown(THEME_CSS, unsafe_allow_html=True)