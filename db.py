"""db.py - penyimpanan permanen DaunCerdas.
Lokal: SQLite (daun.db). Deploy: Postgres lewat DATABASE_URL (secrets / env)."""
import os

import streamlit as st
from sqlalchemy import (Column, DateTime, Float, Integer, LargeBinary, MetaData,
                        String, Table, Text, create_engine, delete, func, insert, select)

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


def _url():
    try:
        url = st.secrets["DATABASE_URL"]
    except Exception:
        url = os.environ.get("DATABASE_URL", "sqlite:///daun.db")
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


@st.cache_resource
def engine():
    eng = create_engine(_url(), pool_pre_ping=True)
    meta.create_all(eng)  # tabel dibuat otomatis kalau belum ada
    return eng


def list_book(siswa):
    with engine().connect() as c:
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
    with engine().begin() as c:
        c.execute(insert(koleksi).values(siswa=siswa, **vals))


def delete_book(siswa, entry_id):
    with engine().begin() as c:
        c.execute(delete(koleksi).where(koleksi.c.siswa == siswa, koleksi.c.id == entry_id))


def list_compare(siswa):
    with engine().connect() as c:
        rows = c.execute(
            select(perbandingan).where(perbandingan.c.siswa == siswa).order_by(perbandingan.c.dibuat)
        ).fetchall()
    keys = ("waktu", "daun_a", "daun_b", "ciri_pembeda", "bukti")
    return [{k: r._mapping[k] for k in keys} for r in rows]


def add_compare(siswa, row):
    with engine().begin() as c:
        c.execute(insert(perbandingan).values(siswa=siswa, **row))


def clear_all(siswa):
    with engine().begin() as c:
        c.execute(delete(koleksi).where(koleksi.c.siswa == siswa))
        c.execute(delete(perbandingan).where(perbandingan.c.siswa == siswa))