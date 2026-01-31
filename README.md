# Moodle Automation - Auto Clicker

An automation application for managing Moodle Lepkom Gunadarma courses automatically. This tool helps speed up the process of editing Post Tests, Exams, and Upload Assignments for various material categories (Fundamental, Beginner, Intermediate, and Project).

## 📋 Project Description

This project is an automation tool built using **Streamlit** and **Playwright** to automate the course editing process on the Moodle Lepkom Gunadarma platform. This tool is very useful for admins or instructors who need to batch update open/close dates for various materials.

### ✨ Main Features:
- ✅ Automatic login to Moodle Lepkom
- ✅ Batch edit Post Tests (1-8)
- ✅ Batch edit Exams (1-3)
- ✅ Edit Upload Activity for Fundamental/Beginner
- ✅ Edit Upload Exam for Intermediate
- ✅ Edit Upload Project (Report + File) for Project
- ✅ Set Open/Close dates globally
- ✅ User-friendly UI with Streamlit
- ✅ Real-time logging and progress tracking

### 🎯 Intended For:
This tool is intended for:
- Moodle Lepkom Gunadarma Admins
- Instructors/Lecturers managing Lepkom courses
- Anyone who needs to batch update course settings

---

## 🚀 Installation & Setup

### 1️⃣ Clone Project

```bash
git clone <repository-url>
cd moodle-clicker
```

### 2️⃣ Install Dependencies

Make sure Python is installed (minimum Python 3.8+). Then install dependencies:

```bash
pip install streamlit
pip install playwright
```

### 3️⃣ Install Playwright Browser

After installing playwright, run the following command to download Chromium browser:

```bash
playwright install chromium
```

> **💡 Tips:** If `playwright` command is not found, use:
> ```bash
> python -m playwright install chromium
> ```

---

## 🎮 How to Run

### ⚠️ IMPORTANT: Run as Administrator

**This program MUST be run as Administrator** so Playwright can access the browser correctly.

#### Windows:
1. Open **Command Prompt** or **PowerShell** as Administrator:
   - Right-click on **Command Prompt** / **PowerShell**
   - Select **"Run as administrator"**

2. Navigate to project folder:
   ```bash
   cd "...\moodle-clicker\streamlit"
   ```

3. Run Streamlit:
   ```bash
   streamlit run main.py
   ```

4. Browser will automatically open at `http://localhost:8501`

---

## 📖 Usage Guide

### 1. Input Credentials
- Enter your Moodle Lepkom **Username** and **Password**

### 2. Set Global Dates
- **Open Date**: Start date when course/assignment opens
- **Close Date**: End date when course/assignment closes

### 3. Select Materials
- Select materials you want to edit from the dropdown
- You can select multiple materials at once

### 4. Configure Options per Material
- Expand each selected material
- Check the options you want to edit:
  - **Fundamental/Beginner**: Post Test, Exam
  - **Intermediate**: Post Test, Exam, Upload Exam
  - **Project**: Upload Project (Report + File)

### 5. Run Automation
- Click the **"🚀 Run Automation"** button
- Chromium browser will open automatically
- Monitor progress in the right panel
- **DO NOT CLOSE THE BROWSER** until the process is complete

---

## ⚠️ Known Issues & Notes

### 🐛 Existing Bugs:

1. **Program Sometimes Stuck/Hangs**
   - Program occasionally gets stuck when clicking certain elements
   - **Solution**: Manually click the stuck element, the program will continue automatically
   - Usually occurs on anchor links or dropdowns

2. **Browser Must Stay Focused**
   - Don't minimize or switch windows while automation is running
   - Can cause elements not to be detected

3. **Timeout Issues**
   - If internet connection is slow, timeouts may occur
   - **Solution**: Rerun the program or increase timeout in code

### 📝 Tips & Best Practices:

- ✅ **Ensure stable internet connection**
- ✅ **Don't multitask** while the program is running
- ✅ **Monitor log panel** to see progress
- ✅ **Backup data** before running large batch automation
- ✅ **Test with 1-2 materials first** before running all
- ✅ **Run as Administrator** to avoid permission issues

---

## 📁 Project Structure

```
moodle-clicker/
├── streamlit/
│   ├── main.py                    # Main Streamlit app
│   ├── playwright_controller.py   # Playwright automation logic
│   └── const.py                   # Constants (material list, IDs, etc)
├── prototype/                      # Prototype/testing files
└── README.md                       # Documentation (this file)
```

---

## 🛠️ Troubleshooting

### Error: "playwright not found"
```bash
pip install playwright
python -m playwright install chromium
```

### Error: "Permission denied"
- Make sure to run Command Prompt/PowerShell as **Administrator**

### Error: "Element not found"
- Slow internet connection, wait a moment
- Or Moodle is under maintenance
- Try rerunning the program

### Browser doesn't open
- Make sure Chromium is installed: `playwright install chromium`
- Check if antivirus is blocking

---

## 🔧 Advanced Configuration

### Changing Material List
Edit `const.py` file to add/remove materials:

```python
MATERI = {
    "Fundamental": {
        "Material Name": "course_id",
        # add new materials here
    },
    # etc...
}
```

### Changing Timeout
Edit `playwright_controller.py` file, `safe_click` function:

```python
def safe_click(locator, retries=3, timeout=10000, force_js=False):
    # Change timeout (in milliseconds)
    # Default: 10000ms = 10 seconds
```

---

## 📞 Support & Contribution

If you find bugs or have improvement suggestions:
1. Create an issue in the repository
2. Or contact the developer

---

## ⚖️ Disclaimer

This tool was created to facilitate admin/instructor work. Use wisely and make sure you have appropriate access to Moodle Lepkom. The developer is not responsible for misuse of this tool.

---

## 📝 License

Free to use for educational purposes.

---

**Happy Automating! 🚀**
