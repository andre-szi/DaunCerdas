"""Tema visual DaunCerdas: hangat, lembut, ramah anak SD."""
import streamlit as st

THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;600;700;800&display=swap');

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
.home-mascot { font-size: 7rem; line-height: 1; text-align: center; }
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
</style>
"""


def apply_theme():
    st.markdown(THEME_CSS, unsafe_allow_html=True)