"""Tampilan halaman Mode Guru & Fasilitator."""
import pandas as pd
import streamlit as st

from ui.lkpd import LKPD_TEXT, build_lkpd_docx


def render_teacher_dashboard(
    book_session,
    compare_session,
    all_missions,
    all_book_summary,
    on_logout,
):
    st.session_state.setdefault("projector_mode", False)

    # ---- Header
    hl, hr = st.columns([2.2, 1])
    with hl:
        st.markdown(
            '<span class="m-pill m-pill-prog" style="margin-bottom:6px;">IPAS Kelas 3–4 · Kurikulum Merdeka</span>'
            '<div style="font-family:Fredoka,sans-serif;font-size:1.65rem;font-weight:700;color:#3B2A20;">'
            'Mode Guru &amp; Fasilitator</div>'
            '<div style="font-size:.88rem;color:#5C5346;margin-bottom:12px;">'
            'Pantau eksplorasi kelas secara kolektif dan pandu diskusi lapangan tanpa menyimpan data pribadi siswa.</div>',
            unsafe_allow_html=True,
        )
    with hr:
        st.markdown(
            '<div style="text-align:right;margin-bottom:8px;">'
            '<span class="b-ok-pill" style="padding:5px 12px;">'
            '<span class="ms-icon" style="font-size:.85rem;">fiber_manual_record</span> Sesi Aktif: Kebun Sekolah</span>'
            '</div>',
            unsafe_allow_html=True,
        )
        if st.button("Keluar Mode Guru", icon=":material/logout:", use_container_width=True):
            on_logout()

    # ---- Mode Proyektor Kelas (opsional)
    if st.session_state.projector_mode:
        with st.container(border=True):
            st.markdown("### :material/cast: Mode Proyektor Kelas — Pertanyaan Pemantik")
            st.markdown(
                "1. **Mengapa daun mangga dan daun singkong memiliki bentuk tulang daun yang berbeda?**\n"
                "2. **Bagian mana dari daun yang membantu tumbuhan menangkap cahaya matahari paling banyak?**\n"
                "3. **Bagaimana cara tulang daun mengantarkan air ke seluruh permukaan daun?**"
            )
            if st.button("Tutup Mode Proyektor", icon=":material/close:"):
                st.session_state.projector_mode = False
                st.rerun()

    # ---- 3 Kolom Utama Dashboard
    col1, col2, col3 = st.columns([1.15, 1.15, 0.95], gap="medium")

    # KOLOM 1: Panduan Diskusi & Diferensiasi
    with col1:
        st.markdown(
            '<div class="g-col-hdr"><span class="g-col-ico"><span class="ms-icon">forum</span></span>'
            '<span>Panduan Diskusi &amp; Fasilitasi</span></div>',
            unsafe_allow_html=True,
        )
        with st.container(border=True):
            st.markdown(
                '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">'
                '<b style="color:#3B2A20;">Pertanyaan Pemantik Kelas Hari Ini</b>'
                '<span class="ms-icon" style="color:#6B6455;">lightbulb</span></div>'
                '<div class="g-q-item"><span class="g-q-num">1</span>'
                '<span>“Mengapa daun singkong dan daun mangga bentuk tulangnya berbeda?”</span></div>'
                '<div class="g-q-item"><span class="g-q-num">2</span>'
                '<span>“Apa fungsi tulang daun bagi tanaman menurut pengamatan kalian di kebun sekolah?”</span></div>'
                '<div class="g-q-item" style="margin-bottom:0;"><span class="g-q-num">3</span>'
                '<span>“Bagaimana air dari akar bisa sampai ke ujung daun yang paling tinggi?”</span></div>',
                unsafe_allow_html=True,
            )

        with st.container(border=True):
            st.markdown(
                '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">'
                '<b style="color:#3B2A20;">Diferensiasi Pembelajaran</b>'
                '<span class="ms-icon" style="color:#2E7D32;">groups</span></div>'
                '<div class="g-diff-green">'
                '<b>Kelompok Bimbingan Visual</b><br>'
                'Bacakan petunjuk bersama atau berpasangan, lalu bandingkan langsung 2 daun nyata di meja kelompok.</div>'
                '<div class="g-diff-amber">'
                '<b>Kelompok Eksplorasi Mandiri</b><br>'
                'Tantang siswa menemukan 3 jenis tulang daun berbeda dan mencatat bukti ciri tepi daunnya.</div>',
                unsafe_allow_html=True,
            )

    # KOLOM 2: Aktivitas Kelas (Agregat Kolektif dari Database)
    with col2:
        st.markdown(
            '<div class="g-col-hdr"><span class="g-col-ico" style="background:#FFE8D6;color:#9E4700;">'
            '<span class="ms-icon">bar_chart</span></span>'
            '<span>Aktivitas Kelas (Agregat Kolektif)</span></div>',
            unsafe_allow_html=True,
        )
        total_specimens = len(all_book_summary)
        c_menyirip = sum(1 for r in all_book_summary if r["tulang"] == "menyirip")
        c_menjari = sum(1 for r in all_book_summary if r["tulang"] == "menjari")
        c_sejajar = sum(1 for r in all_book_summary if r["tulang"] == "sejajar")
        denom = max(total_specimens, 1)

        with st.container(border=True):
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;align-items:center;">'
                f'<div><div style="font-size:.82rem;color:#5C5346;font-weight:700;">Daun Terpindai (Seluruh Siswa)</div>'
                f'<div style="font-family:Fredoka,sans-serif;font-size:1.7rem;font-weight:700;color:#1E5A24;">'
                f'{total_specimens} <span style="font-size:1rem;color:#3B2A20;">Spesimen</span></div></div>'
                f'<span class="m-badge-icon"><span class="ms-icon">spa</span></span>'
                f'</div>',
                unsafe_allow_html=True,
            )

        with st.container(border=True):
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">'
                f'<b style="color:#3B2A20;">Sebaran Bentuk Tulang Daun</b>'
                f'<span class="b-num-pill">Total {total_specimens}</span></div>'
                f'<div style="font-size:.82rem;font-weight:700;display:flex;justify-content:space-between;">'
                f'<span>Menyirip</span><span style="color:#1E5A24;">{c_menyirip}x</span></div>'
                f'<div class="m-prog-bar" style="margin:4px 0 8px;"><div class="m-prog-fill" style="width:{int(100*c_menyirip/denom)}%"></div></div>'
                f'<div style="font-size:.82rem;font-weight:700;display:flex;justify-content:space-between;">'
                f'<span>Menjari</span><span style="color:#C97A16;">{c_menjari}x</span></div>'
                f'<div class="m-prog-bar" style="margin:4px 0 8px;"><div class="m-prog-fill" style="width:{int(100*c_menjari/denom)}%;background:#E6A100;"></div></div>'
                f'<div style="font-size:.82rem;font-weight:700;display:flex;justify-content:space-between;">'
                f'<span>Sejajar</span><span style="color:#B85E1B;">{c_sejajar}x</span></div>'
                f'<div class="m-prog-bar" style="margin:4px 0 2px;"><div class="m-prog-fill" style="width:{int(100*c_sejajar/denom)}%;background:#C85A32;"></div></div>',
                unsafe_allow_html=True,
            )

        total_students = len({r["siswa"] for r in all_missions}) if all_missions else 0
        done_students = len({r["siswa"] for r in all_missions if r["is_completed"]}) if all_missions else 0
        pct_done = int(round(100 * done_students / total_students)) if total_students else 0
        with st.container(border=True):
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">'
                f'<div><b style="color:#3B2A20;">{done_students} Siswa Meraih Lencana ({pct_done}%)</b><br>'
                f'<span style="font-size:.78rem;color:#6B6455;">Dari {total_students} kode siswa aktif di database</span></div>'
                f'<span class="b-ok-pill">{pct_done}%</span></div>'
                f'<div class="m-prog-bar"><div class="m-prog-fill" style="width:{pct_done}%"></div></div>',
                unsafe_allow_html=True,
            )

    # KOLOM 3: Perangkat Ajar & Jaminan Privasi
    with col3:
        st.markdown(
            '<div class="g-col-hdr"><span class="g-col-ico" style="background:#FFE4CC;color:#B85E1B;">'
            '<span class="ms-icon">bolt</span></span>'
            '<span>Perangkat Ajar &amp; Aksi Cepat</span></div>',
            unsafe_allow_html=True,
        )
        with st.container(border=True):
            st.download_button(
                "Unduh LKPD Format Word (.docx)",
                build_lkpd_docx(),
                "LKPD_struktur_daun.docx",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                icon=":material/download:",
                type="primary",
                use_container_width=True,
            )
            st.download_button(
                "Unduh LKPD Teks (.txt)",
                LKPD_TEXT.encode("utf-8"),
                "LKPD_struktur_daun.txt",
                icon=":material/description:",
                use_container_width=True,
            )
            if st.button("Tampilkan ke Proyektor Kelas", icon=":material/cast:", use_container_width=True):
                st.session_state.projector_mode = not st.session_state.projector_mode
                st.rerun()

        st.markdown(
            '<div class="g-privacy">'
            '<div style="font-weight:800;display:flex;align-items:center;gap:6px;margin-bottom:6px;">'
            '<span class="ms-icon">verified_user</span> Jaminan Privasi Kelas</div>'
            'DaunCerdas tidak mengumpulkan nama lengkap, foto wajah, atau akun pribadi siswa. '
            'Data disimpan menggunakan kode siswa anonim untuk keperluan observasi kelas.'
            '</div>',
            unsafe_allow_html=True,
        )

    st.warning("Hasil komputer adalah heuristik prototipe. Luruskan bila tidak sesuai pengamatan atau materi.", icon=":material/info:")

    # ---- Detail Data Kelas (Tabs)
    tab_misi, tab_obs, tab_lkpd = st.tabs(["Progres Misi Siswa", "Lembar Observasi Sesi Ini", "Pratinjau LKPD"])
    with tab_misi:
        if all_missions:
            df_m = pd.DataFrame(all_missions)
            summary_rows = []
            for kode_siswa, grp in df_m.groupby("siswa", sort=True):
                done_rows = grp[grp["is_completed"]]
                badges = ", ".join(done_rows["badge_name"].tolist()) if not done_rows.empty else "-"
                summary_rows.append({
                    "Kode Siswa": kode_siswa,
                    "Misi Selesai": f"{len(done_rows)}/{len(grp)}",
                    "Lencana Diraih": badges,
                })
            st.markdown("**Ringkasan per Siswa**")
            st.dataframe(pd.DataFrame(summary_rows), hide_index=True, use_container_width=True)

            st.markdown("**Detail Progres Misi (Database)**")
            detail_df = df_m[["siswa", "judul", "progress", "target", "is_completed", "badge_name", "completed_at"]].rename(columns={
                "siswa": "Kode Siswa",
                "judul": "Misi",
                "progress": "Progres",
                "target": "Target",
                "is_completed": "Selesai",
                "badge_name": "Lencana",
                "completed_at": "Waktu Selesai",
            })
            st.dataframe(detail_df, hide_index=True, use_container_width=True)
            st.download_button(
                "Unduh Progres Misi (.csv)",
                detail_df.to_csv(index=False).encode("utf-8"),
                "progres_misi_siswa.csv",
                "text/csv",
                icon=":material/download:",
            )
        else:
            st.info("Belum ada data progres misi siswa di database.")

    with tab_obs:
        if book_session:
            df = pd.DataFrame([{k: v for k, v in e.items() if k not in ("foto", "id")} for e in book_session])
            st.dataframe(df, hide_index=True, use_container_width=True)
            st.download_button(
                "Unduh CSV (tanpa foto)",
                df.to_csv(index=False).encode("utf-8"),
                "observasi_daun.csv",
                "text/csv",
                icon=":material/download:",
            )
            agree = sum(1 for e in book_session if e["tebakan"] == e["tulang"])
            st.caption(f"Tebakan siswa sama dengan petunjuk komputer: {agree}/{len(book_session)} (hanya gambaran sesi ini).")
        else:
            st.info("Belum ada data observasi pada sesi ini.")
        if compare_session:
            st.markdown("**Lembar perbandingan**")
            st.dataframe(pd.DataFrame(compare_session), hide_index=True, use_container_width=True)

    with tab_lkpd:
        st.code(LKPD_TEXT, language=None)
