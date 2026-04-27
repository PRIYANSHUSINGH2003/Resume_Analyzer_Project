import os
import sys
from datetime import datetime

# ===============================
# PYINSTALLER SAFE PATH
# ===============================
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS   # when running EXE
    except Exception:
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    return os.path.join(base_path, relative_path)


OUTPUT_FOLDER = resource_path("output")
LOG_FILE = os.path.join(OUTPUT_FOLDER, "log.txt")


def write_log(message):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(f"{datetime.now()} : {message}\n")