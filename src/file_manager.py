import os
import csv
import sys
from openpyxl import Workbook

# ===============================
# PYINSTALLER SAFE PATH FUNCTION
# ===============================
def resource_path(relative_path):
    """Get absolute path (works for EXE & Python both)"""
    try:
        base_path = sys._MEIPASS   # when running EXE
    except Exception:
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    return os.path.join(base_path, relative_path)


# ===== FOLDERS =====
RESUME_FOLDER = resource_path("resumes")
CONFIG_FOLDER = resource_path("config")
OUTPUT_FOLDER = resource_path("output")

SKILLS_FILE = os.path.join(CONFIG_FOLDER, "skills.txt")
RANKING_FILE = os.path.join(OUTPUT_FOLDER, "ranking.csv")
SHORTLIST_FILE = os.path.join(OUTPUT_FOLDER, "shortlisted.txt")
EXCEL_FILE = os.path.join(OUTPUT_FOLDER, "Resume_Report.xlsx")


# ===============================
# LOAD SKILLS
# ===============================
def load_skills():
    skills = {}

    os.makedirs(CONFIG_FOLDER, exist_ok=True)

    if not os.path.exists(SKILLS_FILE):
        open(SKILLS_FILE, "w", encoding="utf-8").close()

    with open(SKILLS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            try:
                skill, points = line.rsplit(",", 1)
                skills[skill.strip().lower()] = int(points.strip())
            except:
                print(f"⚠ Skipped invalid skill line: {line}")

    return skills


# ===============================
# SAVE RESUME
# ===============================
def save_resume(name, text):
    os.makedirs(RESUME_FOLDER, exist_ok=True)
    path = os.path.join(RESUME_FOLDER, f"{name}.txt")

    with open(path, "w", encoding="utf-8") as file:
        file.write(text)


# ===============================
# LOAD ALL RESUMES
# ===============================
def get_all_resumes():
    resumes = []
    os.makedirs(RESUME_FOLDER, exist_ok=True)

    for file in os.listdir(RESUME_FOLDER):
        if file.endswith(".txt"):
            path = os.path.join(RESUME_FOLDER, file)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                resumes.append((file.replace(".txt", ""), content))
            except Exception as e:
                print(f"⚠ Error reading {file}: {e}")

    return resumes


# ===============================
# SAVE CSV RANKING
# ===============================
def save_ranking(results):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    with open(RANKING_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Candidate", "Score"])
        for row in results:
            writer.writerow(row)


# ===============================
# SAVE SHORTLIST TXT
# ===============================
def save_shortlist(results):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    with open(SHORTLIST_FILE, "w", encoding="utf-8") as file:
        file.write("🏆 Top Candidates\n\n")
        for name, score in results[:3]:
            file.write(f"{name} - Score: {score}\n")


# ===============================
# SAVE EXCEL REPORT
# ===============================
def save_excel_report(results):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    wb = Workbook()
    ws = wb.active
    ws.title = "Resume Ranking"

    ws.append(["Rank", "Candidate Name", "Score", "Status"])

    rank = 1
    for name, score in results:
        status = "SHORTLISTED" if rank <= 3 else "REJECTED"
        ws.append([rank, name.upper(), score, status])
        rank += 1

    ws.column_dimensions["A"].width = 8
    ws.column_dimensions["B"].width = 25
    ws.column_dimensions["C"].width = 10
    ws.column_dimensions["D"].width = 18

    wb.save(EXCEL_FILE)