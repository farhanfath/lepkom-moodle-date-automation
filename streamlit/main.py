import streamlit as st
import asyncio
import sys
from const import MATERI, FUNDAMENTAL, BEGINNER, INTERMEDIATE, PROYEK
from playwright_controller import run_playwright

# Fix untuk Windows
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

CATEGORY_MAP = {
    "Fundamental": FUNDAMENTAL,
    "Beginner": BEGINNER,
    "Intermediate": INTERMEDIATE,
    "Proyek": PROYEK
}

st.title("Moodle Automation")

# Full width layout dengan sidebar-like style
st.markdown("""
<style>
    .block-container {
        padding-left: 12rem;
        padding-right: 12rem;
        max-width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# Buat 2 kolom: kiri untuk input (40%), kanan untuk log (60%)
col_left, col_right = st.columns([2, 3])

with col_left:
    st.markdown("### 🔐 Login")
    USERNAME = st.text_input("Username")
    PASSWORD = st.text_input("Password", type="password")

    st.markdown("### 📅 Tanggal Global")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Open Date**")
        day_open = st.number_input("Day", min_value=1, max_value=31, value=1, key="open_day")
        month_open = st.selectbox("Month", ["January","February","March","April","May","June","July","August","September","October","November","December"], index=11, key="open_month")
        year_open = st.number_input("Year", min_value=2023, max_value=2100, value=2025, key="open_year")
    with col2:
        st.markdown("**Close Date**")
        day_close = st.number_input("Day", min_value=1, max_value=31, value=5, key="close_day")
        month_close = st.selectbox("Month", ["January","February","March","April","May","June","July","August","September","October","November","December"], index=11, key="close_month")
        year_close = st.number_input("Year", min_value=2023, max_value=2100, value=2025, key="close_year")

    st.markdown("### 📚 Pilih Materi")
    flat_materi = {}
    for turunan, materi_dict in MATERI.items():
        for nama_materi, courseid in materi_dict.items():
            key = f"{turunan} - {nama_materi}"
            flat_materi[key] = (turunan, courseid)

    selected_materi = st.multiselect("Materi yang dipilih", options=list(flat_materi.keys()))

    # Opsi per materi
    st.markdown("### ⚙️ Opsi per Materi")
    materi_options = {}
    for key in selected_materi:
        turunan, _ = flat_materi[key]

        with st.expander(key):
            opts = {}

            if turunan in ["Fundamental", "Beginner"]:
                col1, col2 = st.columns(2)
                with col1:
                    opts["post_test"] = st.checkbox("Edit Post Test", key=f"{key}_post")
                with col2:
                    opts["ujian"] = st.checkbox("Edit Ujian", key=f"{key}_ujian")

            elif turunan == "Intermediate":
                col1, col2, col3 = st.columns(3)
                with col1:
                    opts["post_test"] = st.checkbox("Edit Post Test", key=f"{key}_post")
                with col2:
                    opts["ujian"] = st.checkbox("Edit Ujian", key=f"{key}_ujian")
                with col3:
                    opts["upload_ujian"] = st.checkbox("Edit Upload Ujian", key=f"{key}_upload_ujian")

            elif turunan == "Proyek":
                opts["upload_proyek"] = st.checkbox(
                    "Edit Upload Proyek (Laporan + File)",
                    key=f"{key}_upload_proyek"
                )

            materi_options[key] = opts

with col_right:
    st.markdown("### 📋 Log & Progress")
    status_container = st.empty()
    progress_bar = st.progress(0)
    log_container = st.empty()

# Tombol Run di bawah kolom kiri
with col_left:
    st.markdown("---")
    run_button = st.button("🚀 Run Automation", type="primary", use_container_width=True)

if run_button:
    if not USERNAME or not PASSWORD:
        with col_left:
            st.warning("Masukkan username dan password dulu!")
    elif not selected_materi:
        with col_left:
            st.warning("Pilih minimal 1 materi!")
    else:
        # Buat event loop baru
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        try:
            run_playwright(
                USERNAME, PASSWORD, materi_options, flat_materi, CATEGORY_MAP,
                day_open, month_open, year_open, 
                day_close, month_close, year_close,
                status_container, log_container, progress_bar
            )
            with col_right:
                status_container.success("✅ Automation selesai!")
        except Exception as e:
            with col_right:
                status_container.error(f"❌ Error: {str(e)}")
        finally:
            loop.close()