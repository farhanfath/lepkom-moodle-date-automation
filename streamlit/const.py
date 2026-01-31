from datetime import date, timedelta

# === Constants ===
# COMMON
KAMPUS_J5 = "36"
PENGULANGAN = "40"
LEPKOM_URL= "https://kursusvmlepkom.gunadarma.ac.id/login/index.php"

# YOUR DATA
USERNAME = "USERNAME"
PASSWORD = "PASSWORD"

# TURUNAN
FUNDAMENTAL = "41"
BEGINNER = "43"
INTERMEDIATE = "44"
PROYEK = "45"

# ====== LIST MATERI ======
MATERI = {
    "Fundamental": {
        "Web for Beginner": "925",
        "Desktop": "108",
        "DBMS": "107",
        "Web": "104",
        "Network": "103",
    },
    "Beginner": {
        "Intro Golang": "1070",
        "DB Beginner": "1068",
        "Java Beginner": "117",
        "Oracle Beginner": "115",
        "Cisco Beginner": "111",
        "Golang Beginner": "109",
        "SQL Server Beginner": "853",
        "C# Beginner": "854",
        "Microsoft Beginner": "1015",
    },
    "Intermediate": {
        "SQL Server Intermediate": "851",
        "Java Intermediate": "116",
        "Golang Intermediate": "114",
        "Oracle Intermediate": "113",
        "Cisco Intermediate": "112",
        "C# Intermediate": "855",
        "Microsoft Intermediate": "1014",
    },
    "Proyek": {
        "Proyek SQL Server": "946",
        "Proyek Java": "121",
        "Proyek Oracle": "120",
        "Proyek Cisco": "119",
        "Proyek Java (Lanjutan)": "118",
    },
}

# DATE PICKER
MONTH = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

DATE = [
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
    "17",
    "18",
    "19",
    "20",
    "21",
    "22",
    "23",
    "24",
    "25",
    "26",
    "27",
    "28",
    "29",
    "30",
    "31"
]

YEAR = [
    "2025",
    "2026",
    "2027",
    "2028",
    "2029",
    "2030"
]

MONTH_TO_NUM = {name: i+1 for i, name in enumerate(MONTH)}
NUM_TO_MONTH = {i+1: name for i, name in enumerate(MONTH)}

def add_days_str(d, m, y, delta=1):
    """
    d, m, y: string dari dropdown (contoh: "31", "January", "2025")
    return: string juga, siap dipakai ke select_option
    """
    base = date(int(y), MONTH_TO_NUM[m], int(d))
    new = base + timedelta(days=delta)
    return str(new.day), NUM_TO_MONTH[new.month], str(new.year)