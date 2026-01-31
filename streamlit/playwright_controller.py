import time
from playwright.sync_api import sync_playwright
import streamlit as st
from const import add_days_str

# Global variables untuk logging
_log_messages = []

def add_log(message, status_container=None, log_container=None):
    """Tambah log message"""
    _log_messages.append(message)
    if log_container:
        with log_container:
            st.text_area("📋 Log Proses", value="\n".join(_log_messages), height=300, key=f"log_{len(_log_messages)}")

def update_status(message, status_container=None):
    """Update status saat ini"""
    if status_container:
        status_container.info(f"⚙️ {message}")

def update_progress(current, total, progress_bar=None):
    """Update progress bar"""
    if progress_bar:
        progress_bar.progress(current / total)

def safe_click(locator, retries=3, timeout=10000, force_js=False):
    """Click dengan retry + scroll into view"""
    for i in range(retries):
        try:
            locator.wait_for(state='visible', timeout=timeout)
            locator.scroll_into_view_if_needed()
            time.sleep(0.3)
            
            if force_js:
                # Pakai JavaScript click untuk elemen yang stubborn
                locator.evaluate('el => el.click()')
            else:
                locator.click()
            return True
        except Exception as e:
            print(f"Retry {i+1} for {locator} due to {e}")
            time.sleep(2)
    raise Exception(f"Failed to click {locator}")

def safe_click_anchor(page, href_contains):
    """Khusus untuk anchor link yang suka stuck"""
    try:
        # Tunggu element muncul
        page.wait_for_selector(f'a[href*="{href_contains}"]', timeout=5000)
        
        # Scroll + click pakai JavaScript langsung
        page.evaluate(f'''
            const link = document.querySelector('a[href*="{href_contains}"]');
            if (link) {{
                link.scrollIntoView({{ behavior: "smooth", block: "center" }});
                setTimeout(() => link.click(), 300);
            }}
        ''')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Failed to click anchor {href_contains}: {e}")
        raise

def edit_post_test(page, day_open, month_open, year_open, day_close, month_close, year_close):
    for i in range(1, 9):
        name = f"Post Test {i}"
        safe_click(page.locator(f'div.activity-item[data-activityname="{name}"] a.stretched-link'))
        safe_click(page.locator('a.nav-link:has-text("Settings")'))
        
        # Pakai safe_click_anchor untuk anchor link
        safe_click_anchor(page, "#id_timingcontainer")
        
        # open
        page.locator('#id_timeopen_day').select_option(str(day_open))
        page.locator('#id_timeopen_month').select_option(month_open)
        page.locator('#id_timeopen_year').select_option(str(year_open))
        # close
        page.locator('#id_timeclose_day').select_option(str(day_close))
        page.locator('#id_timeclose_month').select_option(month_close)
        page.locator('#id_timeclose_year').select_option(str(year_close))
        safe_click(page.locator('#id_submitbutton2'))

def edit_ujian(page, day_open, month_open, year_open, day_close, month_close, year_close):
    for i in range(1, 4):
        name = f"Ujian {i}"
        safe_click(page.locator(f'div.activity-item[data-activityname="{name}"] a.stretched-link'))
        safe_click(page.locator('a.nav-link:has-text("Settings")'))
        
        # Pakai safe_click_anchor untuk anchor link
        safe_click_anchor(page, "#id_timingcontainer")
        
        # open
        page.locator('#id_timeopen_day').select_option(str(day_open))
        page.locator('#id_timeopen_month').select_option(month_open)
        page.locator('#id_timeopen_year').select_option(str(year_open))
        # close
        page.locator('#id_timeclose_day').select_option(str(day_close))
        page.locator('#id_timeclose_month').select_option(month_close)
        page.locator('#id_timeclose_year').select_option(str(year_close))
        safe_click(page.locator('#id_submitbutton2'))

def edit_act_8(page, day_open, month_open, year_open, day_due, month_due, year_due, day_cutoff, month_cutoff, year_cutoff):
    safe_click(page.locator('span.instancename:has-text("Upload Activity")'))
    safe_click(page.locator('a.nav-link:has-text("Settings")'))
    
    # Pakai safe_click_anchor untuk anchor link
    safe_click_anchor(page, "#id_availabilitycontainer")
    
    # open
    page.locator('#id_allowsubmissionsfromdate_day').select_option(str(day_open))
    page.locator('#id_allowsubmissionsfromdate_month').select_option(month_open)
    page.locator('#id_allowsubmissionsfromdate_year').select_option(str(year_open))
    # due
    page.locator('#id_duedate_day').select_option(str(day_due))
    page.locator('#id_duedate_month').select_option(month_due)
    page.locator('#id_duedate_year').select_option(str(year_due))
    # closed
    page.locator('#id_cutoffdate_day').select_option(str(day_cutoff))
    page.locator('#id_cutoffdate_month').select_option(month_cutoff)
    page.locator('#id_cutoffdate_year').select_option(str(year_cutoff))
    safe_click(page.locator('#id_submitbutton2'))
    
def edit_upload_ujian(page, day_open, month_open, year_open, day_due, month_due, year_due, day_cutoff, month_cutoff, year_cutoff):
    safe_click(page.locator('span.instancename:has-text("Upload UJIAN")'))
    safe_click(page.locator('a.nav-link:has-text("Settings")'))
    
    # Pakai safe_click_anchor untuk anchor link
    safe_click_anchor(page, "#id_availabilitycontainer")
    
    # open
    page.locator('#id_allowsubmissionsfromdate_day').select_option(str(day_open))
    page.locator('#id_allowsubmissionsfromdate_month').select_option(month_open)
    page.locator('#id_allowsubmissionsfromdate_year').select_option(str(year_open))
    # due
    page.locator('#id_duedate_day').select_option(str(day_due))
    page.locator('#id_duedate_month').select_option(month_due)
    page.locator('#id_duedate_year').select_option(str(year_due))
    # closed
    page.locator('#id_cutoffdate_day').select_option(str(day_cutoff))
    page.locator('#id_cutoffdate_month').select_option(month_cutoff)
    page.locator('#id_cutoffdate_year').select_option(str(year_cutoff))
    safe_click(page.locator('#id_submitbutton2'))

def edit_upload_proyek(page, day_open, month_open, year_open, day_due, month_due, year_due, day_cutoff, month_cutoff, year_cutoff):
    safe_click(page.locator('span.instancename:has-text("Upload Laporan Akhir")'))
    safe_click(page.locator('a.nav-link:has-text("Settings")'))
    
    # Pakai safe_click_anchor untuk anchor link
    safe_click_anchor(page, "#id_availabilitycontainer")
    
    # open
    page.locator('#id_allowsubmissionsfromdate_day').select_option(str(day_open))
    page.locator('#id_allowsubmissionsfromdate_month').select_option(month_open)
    page.locator('#id_allowsubmissionsfromdate_year').select_option(str(year_open))
    # due
    page.locator('#id_duedate_day').select_option(str(day_due))
    page.locator('#id_duedate_month').select_option(month_due)
    page.locator('#id_duedate_year').select_option(str(year_due))
    # closed
    page.locator('#id_cutoffdate_day').select_option(str(day_cutoff))
    page.locator('#id_cutoffdate_month').select_option(month_cutoff)
    page.locator('#id_cutoffdate_year').select_option(str(year_cutoff))
    safe_click(page.locator('#id_submitbutton2'))
    
def edit_upload_file_laporan_proyek(page, day_open, month_open, year_open, day_due, month_due, year_due, day_cutoff, month_cutoff, year_cutoff):
    safe_click(page.locator('span.instancename:has-text("Upload File Laporan Akhir")'))
    safe_click(page.locator('a.nav-link:has-text("Settings")'))
    
    # Pakai safe_click_anchor untuk anchor link
    safe_click_anchor(page, "#id_availabilitycontainer")
    
    # open
    page.locator('#id_allowsubmissionsfromdate_day').select_option(str(day_open))
    page.locator('#id_allowsubmissionsfromdate_month').select_option(month_open)
    page.locator('#id_allowsubmissionsfromdate_year').select_option(str(year_open))
    # due
    page.locator('#id_duedate_day').select_option(str(day_due))
    page.locator('#id_duedate_month').select_option(month_due)
    page.locator('#id_duedate_year').select_option(str(year_due))
    # closed
    page.locator('#id_cutoffdate_day').select_option(str(day_cutoff))
    page.locator('#id_cutoffdate_month').select_option(month_cutoff)
    page.locator('#id_cutoffdate_year').select_option(str(year_cutoff))
    safe_click(page.locator('#id_submitbutton2'))

def run_playwright(username, password, materi_options, flat_materi, category_map, 
                   day_open, month_open, year_open, day_close, month_close, year_close,
                   status_container=None, log_container=None, progress_bar=None):
    
    global _log_messages
    _log_messages = []  # Reset log
    
    next_d, next_m, next_y = add_days_str(day_close, month_close, year_close)
    
    total_steps = len(materi_options) + 2  # login + navigation + materi
    current_step = 0
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Login
        current_step += 1
        update_status("Logging in...", status_container)
        add_log("🔐 Logging in to Moodle...", status_container, log_container)
        update_progress(current_step, total_steps, progress_bar)
        
        page.goto("https://kursusvmlepkom.gunadarma.ac.id/login/index.php")
        time.sleep(2)
        page.fill("#username", username)
        time.sleep(1)
        page.fill("#password", password)
        time.sleep(1)
        safe_click(page.locator("button[type='submit']"))
        add_log("✅ Login berhasil", status_container, log_container)

        # Navigation
        current_step += 1
        update_status("Navigating to course management...", status_container)
        add_log("🔍 Navigating to course management...", status_container, log_container)
        update_progress(current_step, total_steps, progress_bar)
        
        safe_click_anchor(page, "https://kursusvmlepkom.gunadarma.ac.id/admin/search.php")
        time.sleep(1)
        safe_click(page.locator('a[href="#linkcourses"]'))
        time.sleep(1)
        safe_click(page.locator('a[href="https://kursusvmlepkom.gunadarma.ac.id/course/management.php"]'))
        
        safe_click_anchor(page, "https://kursusvmlepkom.gunadarma.ac.id/course/management.php?categoryid=36") # kampus j5
        safe_click_anchor(page, "https://kursusvmlepkom.gunadarma.ac.id/course/management.php?categoryid=40") # pengulangan
        add_log("✅ Navigation berhasil", status_container, log_container)

        for idx, (key, opts) in enumerate(materi_options.items(), 1):
            current_step += 1
            turunan, courseid = flat_materi[key]
            categoryid = category_map[turunan]

            update_status(f"Processing {key} ({idx}/{len(materi_options)})", status_container)
            add_log(f"\n{'='*50}", status_container, log_container)
            add_log(f"⚙️  Processing [{idx}/{len(materi_options)}]: {key}", status_container, log_container)
            add_log(f"   Category ID: {categoryid} | Course ID: {courseid}", status_container, log_container)
            update_progress(current_step, total_steps, progress_bar)

            # Navigate to course
            add_log(f"   🔗 Opening course...", status_container, log_container)
            safe_click(page.locator(f'a.categoryname.aalink[href*="{categoryid}"]'))
            safe_click(page.locator(f'a.coursename.aalink[href*="categoryid={categoryid}&courseid={courseid}"]'))
            safe_click(page.locator(f'a[href*="course/view.php?id={courseid}"]'))

            # ======================
            # FUNDAMENTAL / BEGINNER
            # ======================
            
            # Run opsi sesuai checkbox
            if opts.get("post_test"):
                add_log("✏️ Editing Post Test (1-8)...", status_container, log_container)
                edit_post_test(page, day_open, month_open, year_open, day_close, month_close, year_close)
                add_log("✅ Post Test selesai", status_container, log_container)

                add_log("📤 Editing Upload Activity...", status_container, log_container)
                edit_act_8(
                    page,
                    day_open, month_open, year_open,
                    day_close, month_close, year_close,
                    next_d, next_m, next_y
                )
                add_log("✅ Upload Activity selesai", status_container, log_container)
                
            if opts.get("ujian"):
                add_log("📝 Editing Ujian (1-3)...", status_container, log_container)
                edit_ujian(page, day_open, month_open, year_open, day_close, month_close, year_close)
                add_log("✅ Ujian selesai", status_container, log_container)
    
            add_log(f"✅ {key} SELESAI", status_container, log_container)
            
            # ======================
            # INTERMEDIATE
            # ======================
            if opts.get("upload_ujian"):
                add_log("📤 Editing Upload Ujian...", status_container, log_container)
                edit_upload_ujian(
                    page,
                    day_open, month_open, year_open,
                    day_close, month_close, year_close,
                    next_d, next_m, next_y
                )
                add_log("✅ Upload Ujian selesai", status_container, log_container)

            # ======================
            # PROYEK
            # ======================
            if opts.get("upload_proyek"):
                add_log("📦 Editing Upload Proyek...", status_container, log_container)

                edit_upload_proyek(
                    page,
                    day_open, month_open, year_open,
                    day_close, month_close, year_close,
                    next_d, next_m, next_y
                )

                edit_upload_file_laporan_proyek(
                    page,
                    day_open, month_open, year_open,
                    day_close, month_close, year_close,
                    next_d, next_m, next_y
                )

                add_log("✅ Upload Proyek (Laporan + File) selesai", status_container, log_container)
            
            # Back to course management sebelum lanjut ke materi berikutnya
            if idx < len(materi_options):  # Kalau bukan materi terakhir
                add_log(f"   🔙 Back to course management...", status_container, log_container)
                safe_click_anchor(page, "https://kursusvmlepkom.gunadarma.ac.id/admin/search.php")
                time.sleep(1)
                safe_click(page.locator('a[href="#linkcourses"]'))
                time.sleep(1)
                safe_click(page.locator('a[href="https://kursusvmlepkom.gunadarma.ac.id/course/management.php"]'))
                time.sleep(0.5)
                # open lepkom pengulangan
                safe_click_anchor(page, "https://kursusvmlepkom.gunadarma.ac.id/course/management.php?categoryid=36") # kampus j5
                safe_click_anchor(page, "https://kursusvmlepkom.gunadarma.ac.id/course/management.php?categoryid=40") # pengulangan
                add_log(f"   ✅ Ready for next course", status_container, log_container)

        add_log(f"\n{'='*50}", status_container, log_container)
        add_log("🎉 SEMUA AUTOMATION SELESAI!", status_container, log_container)
        update_progress(1.0, 1.0, progress_bar)
        browser.close()