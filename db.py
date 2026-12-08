"""db.py - penyimpanan permanen DaunCerdas.
Lokal: SQLite (daun.db). Deploy: Postgres lewat DATABASE_URL (secrets / env)."""
from datetime import datetime
import os

import streamlit as st
from sqlalchemy import (Boolean, Column, DateTime, Float, Integer, LargeBinary, MetaData,
                        String, Table, Text, create_engine, delete, func, insert, select, update)

meta = MetaData()

koleksi = Table(
    "koleksi", meta,
    Column("id", String(40), primary_key=True),
    Column("siswa", String(60), index=True, nullable=False),
    Column("dibuat", DateTime, server_default=func.now()),
    Column("waktu", String(20)),
    Column("foto", LargeBinary),
    Column("tulang", String(60)),
    Column("tepi", String(60)),
    Column("bentuk", String(100)),
    Column("keyakinan", String(30)),
    Column("hijau", Float),
    Column("tebakan", String(60)),
    Column("kesimpulan", Text),
)

perbandingan = Table(
    "perbandingan", meta,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("siswa", String(60), index=True, nullable=False),
    Column("dibuat", DateTime, server_default=func.now()),
    Column("waktu", String(20)),
    Column("daun_a", String(100)),
    Column("daun_b", String(100)),
    Column("ciri_pembeda", Text),
    Column("bukti", Text),
)

misi_siswa = Table(
    "misi_siswa", meta,
    Column("siswa", String(60), primary_key=True),
    Column("mission_id", String(60), primary_key=True),
    Column("progress", Integer, nullable=False, default=0),
    Column("target", Integer, nullable=False),
    Column("is_completed", Boolean, nullable=False, default=False),
    Column("badge_name", String(100), nullable=False),
    Column("completed_at", String(30), nullable=True),
)

MISSIONS = [
    {
        "mission_id": "menyirip_2",
        "judul": "Detektif Tulang Menyirip",
        "desk": "Kumpulkan 2 daun bertulang menyirip.",
        "target": 2,
        "badge_name": "Pakar Tulang Daun",
        "pred": lambda e: e.get("tulang") == "menyirip",
    },
    {
        "mission_id": "tepi_bergerigi_1",
        "judul": "Pemburu Tepi Bergerigi",
        "desk": "Temukan 1 daun dengan tepi bergerigi.",
        "target": 1,
        "badge_name": "Mata Tajam",
        "pred": lambda e: e.get("tepi") == "bergerigi",
    },
    {
        "mission_id": "daun_ramping_1",
        "judul": "Si Daun Ramping",
        "desk": "Temukan 1 daun berbentuk lanset atau memanjang.",
        "target": 1,
        "badge_name": "Detektif Bentuk",
        "pred": lambda e: str(e.get("bentuk") or "").startswith(("lanset", "memanjang")),
    },
    {
        "mission_id": "tulang_sejajar_1",
        "judul": "Tulang Sejajar",
        "desk": "Temukan 1 daun bertulang sejajar (misalnya daun pisang atau jagung).",
        "target": 1,
        "badge_name": "Penjelajah Rumput",
        "pred": lambda e: e.get("tulang") == "sejajar",
    },
    {
        "mission_id": "hijau_80_1",
        "judul": "Daun Paling Hijau (menurut kamera)",
        "desk": "Temukan daun dengan kehijauan di atas 80% pada fotonya.",
        "target": 1,
        "badge_name": "Mata Elang Warna",
        "pred": lambda e: float(e.get("hijau") or 0) >= 0.8,
    },
]
MISSION_MAP = {m["mission_id"]: m for m in MISSIONS}


def _url():
    try:
        url = st.secrets["DATABASE_URL"]
    except Exception:
        url = os.environ.get("DATABASE_URL", "sqlite:///daun.db")
    # apa pun bentuk awalan Postgres-nya, paksa pakai driver psycopg2
    for awalan in ("postgres://", "postgresql://", "postgresql+psycopg://", "postgresql+psycopg2://"):
        if url.startswith(awalan):
            url = "postgresql+psycopg2://" + url[len(awalan):]
            break
    return url


_tables_ready = False


@st.cache_resource
def engine():
    eng = create_engine(_url(), pool_pre_ping=True)
    meta.create_all(eng)  # tabel dibuat otomatis kalau belum ada
    return eng


def _eng():
    global _tables_ready
    eng = engine()
    if not _tables_ready:
        meta.create_all(eng)
        _tables_ready = True
    return eng


def list_book(siswa):
    with _eng().connect() as c:
        rows = c.execute(
            select(koleksi).where(koleksi.c.siswa == siswa).order_by(koleksi.c.dibuat)
        ).fetchall()
    out = []
    for r in rows:
        d = dict(r._mapping)
        d.pop("siswa"); d.pop("dibuat")
        d["foto"] = bytes(d["foto"])  # Postgres mengembalikan memoryview
        out.append(d)
    return out


def add_book(siswa, e):
    vals = {**e, "hijau": float(e["hijau"])}  # numpy.float64 tidak bisa masuk Postgres
    with _eng().begin() as c:
        c.execute(insert(koleksi).values(siswa=siswa, **vals))
    return sync_missions(siswa)


def delete_book(siswa, entry_id):
    with _eng().begin() as c:
        c.execute(delete(koleksi).where(koleksi.c.siswa == siswa, koleksi.c.id == entry_id))
    return sync_missions(siswa)


def list_compare(siswa):
    with _eng().connect() as c:
        rows = c.execute(
            select(perbandingan).where(perbandingan.c.siswa == siswa).order_by(perbandingan.c.dibuat)
        ).fetchall()
    keys = ("waktu", "daun_a", "daun_b", "ciri_pembeda", "bukti")
    return [{k: r._mapping[k] for k in keys} for r in rows]


def add_compare(siswa, row):
    with _eng().begin() as c:
        c.execute(insert(perbandingan).values(siswa=siswa, **row))


def clear_all(siswa):
    with _eng().begin() as c:
        c.execute(delete(koleksi).where(koleksi.c.siswa == siswa))
        c.execute(delete(perbandingan).where(perbandingan.c.siswa == siswa))
        c.execute(delete(misi_siswa).where(misi_siswa.c.siswa == siswa))


def sync_missions(siswa):
    """Hitung ulang progres misi siswa dari tabel koleksi secara idempoten dan simpan ke misi_siswa."""
    with _eng().begin() as c:
        rows = c.execute(
            select(
                koleksi.c.id,
                koleksi.c.tulang,
                koleksi.c.tepi,
                koleksi.c.bentuk,
                koleksi.c.hijau,
            ).where(koleksi.c.siswa == siswa)
        ).fetchall()
        entries = [dict(r._mapping) for r in rows]

        existing_rows = c.execute(
            select(misi_siswa).where(misi_siswa.c.siswa == siswa)
        ).fetchall()
        existing = {r._mapping["mission_id"]: dict(r._mapping) for r in existing_rows}

        now_str = datetime.now().strftime("%d/%m/%Y %H:%M")
        results = []
        for spec in MISSIONS:
            mid = spec["mission_id"]
            target = spec["target"]
            progress = min(sum(1 for e in entries if spec["pred"](e)), target)
            is_completed = progress >= target

            prev = existing.get(mid)
            if is_completed:
                completed_at = prev["completed_at"] if (prev and prev.get("completed_at")) else now_str
            else:
                completed_at = None

            payload = {
                "progress": progress,
                "target": target,
                "is_completed": is_completed,
                "badge_name": spec["badge_name"],
                "completed_at": completed_at,
            }
            if prev is None:
                c.execute(insert(misi_siswa).values(siswa=siswa, mission_id=mid, **payload))
            else:
                c.execute(
                    update(misi_siswa)
                    .where(misi_siswa.c.siswa == siswa, misi_siswa.c.mission_id == mid)
                    .values(**payload)
                )

            results.append({
                "mission_id": mid,
                "judul": spec["judul"],
                "desk": spec["desk"],
                **payload,
            })
    return results


def list_missions(siswa):
    """Ambil status misi siswa yang tersinkronisasi dengan database."""
    return sync_missions(siswa)


def list_all_missions():
    """Ambil progres misi & lencana seluruh siswa dari database untuk Mode Guru."""
    with _eng().connect() as c:
        rows = c.execute(
            select(misi_siswa).order_by(misi_siswa.c.siswa, misi_siswa.c.mission_id)
        ).fetchall()
    out = []
    for r in rows:
        d = dict(r._mapping)
        spec = MISSION_MAP.get(d["mission_id"], {})
        d["judul"] = spec.get("judul", d["mission_id"])
        out.append(d)
    return out


def list_all_book_summary():
    """Ambil ringkasan agregat koleksi (tanpa foto) seluruh siswa untuk Mode Guru."""
    with _eng().connect() as c:
        rows = c.execute(select(koleksi.c.siswa, koleksi.c.tulang)).fetchall()
    return [{"siswa": r._mapping["siswa"], "tulang": r._mapping["tulang"]} for r in rows]