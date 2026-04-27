# 📄 Resume Analyzer – Smart Resume Screening System

## 🚀 Project Overview

**Resume Analyzer** ek real-life demand wala Python project hai jo HR, recruiters aur companies ko resumes ko automatically analyze, score aur shortlist karne me help karta hai.

System user se resume text leta hai → skills detect karta hai → score calculate karta hai → Excel report generate karta hai → logs maintain karta hai.

Ye project **File Handling + Automation + Real-world use case** ka perfect combination hai.

---

## 🎯 Real Life Problem

Recruiters ko daily hundreds resumes milte hain:

* Manual screening me time waste hota hai
* Human bias hota hai
* Important candidates miss ho jate hain

👉 Is project ka goal:

* Resume screening automate karna
* Time save karna
* Best candidate shortlist karna

---

## ⭐ Key Features

### 🧾 Resume Input System

User resume text paste kar sakta hai:

```
Enter Candidate Name:
Paste Resume (Type END to finish):
```

### 🧠 Skill Detection Engine

System resume me important skills detect karta hai:

| Skill            | Weight |
| ---------------- | ------ |
| Python           | 20     |
| Java             | 15     |
| Machine Learning | 25     |
| SQL              | 15     |
| React            | 18     |
| NextJS           | 20     |
| MongoDB          | 19     |
| Data Analysis    | 20     |
| Projects         | 10     |
| Experience       | 10     |
| Communication    | 5      |

---

### 📊 Resume Scoring Algorithm

Score calculate hota hai based on:

* Skills present
* Experience keywords
* Project keywords
* Communication keywords

Final Score = Sum of all detected skill weights

---

### 📁 File Handling (Main Part)

Project automatically files create karta hai:

| Folder   | Purpose                     |
| -------- | --------------------------- |
| resumes/ | Individual resume txt files |
| output/  | Excel + logs                |
| config/  | Skill weights               |

Automatically create hota hai:

* Candidate resume file (.txt)
* Excel report (.xlsx)
* Log file (.txt)

---

### 📈 Excel Report Generator

System automatic Excel sheet banata hai:

| Name      | Score | Status   |
| --------- | ----- | -------- |
| Priyanshu | 88    | Selected |
| Raja      | 45    | Rejected |

Status Logic:

* Score > 70 → Selected
* Score < 70 → Rejected

---

### 📝 Logging System

Har activity log file me save hoti hai:

```
2026-04-27 12:05 : Resume saved for Priyanshu
2026-04-27 12:06 : Excel report generated
```

---

## 🏗 Project Structure

```
Resume_Analyzer_Project/
│
├── src/
│   ├── main.py
│   ├── resume_input.py
│   ├── analyzer.py
│   ├── excel_exporter.py
│   ├── logger.py
│
├── resumes/
├── output/
├── config/
│   └── skills.json
│
└── README.md
```

---

## ⚙️ How It Works (Step Flow)

### Step 1 — Resume Input

User resume paste karta hai.

### Step 2 — Resume Save

System resume ko `.txt file` me save karta hai.

### Step 3 — Skill Matching

System keywords search karta hai resume me.

### Step 4 — Score Calculation

Skill weights add karke final score banata hai.

### Step 5 — Excel Report

Sab candidates ka report Excel me save hota hai.

### Step 6 — Logging

Har action log file me store hota hai.

---

## 💻 How to Run Project

### Install Requirements

```bash
pip install openpyxl
```

### Run Project

```bash
python main.py
```

---

## 🪟 Convert to Windows EXE

```bash
pyinstaller --onefile --windowed --name MyApp \
--add-data "../resumes;resumes" \
--add-data "../config;config" \
--add-data "../output;output" \
main.py
```

---

## 🍎 Convert to Mac App

```bash
pyinstaller --onefile --windowed --name MyApp \
--add-data "../resumes:resumes" \
--add-data "../config:config" \
--add-data "../output:output" \
main.py
```

---

## 🎓 Learning Outcomes

Is project se aap seekhoge:

* File Handling
* Text Processing
* Automation
* Excel Handling
* Logging
* Packaging (EXE / APP)
* Real world problem solving

---

## 🔥 Future Improvements

* NLP based resume parsing
* PDF resume upload
* GUI interface
* Email shortlist system
* Web version (Flask/Django)

---

## 👨‍💻 Author Priyanshu Singh

Resume Analyzer Project – File Handling Based Automation System

