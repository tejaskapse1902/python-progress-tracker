# 📘 Progress Tracker (Excel Based)

A simple Python CLI tool to record and track daily progress using an Excel sheet.  
Built with `openpyxl`, this project allows users to add daily task progress and view all records in a clean and easy way.

---

## 🚀 Features

- Add progress entry with:
  - Date (DD-MM-YYYY)
  - Task / Goal name
  - Status (`Done`, `Pending`, `Skipped`)
  - Notes (optional)
- View all progress entries directly in the terminal
- Auto-create Excel file if not present
- Stores data inside `progress_sheet.xlsx`

---

## 🛠 Technologies & Tools

| Tool | Purpose |
|-------|----------|
| Python | Programming |
| openpyxl | Excel file handling |
| datetime | Auto date support |

---

## 📂 Folder Structure
```bash
Progress_Tracker/
│── main.py
└── progress_sheet.xlsx
```
---

## ▶ How to Run the Project

### **1️⃣ Clone or download the project**
```bash
git clone https://github.com/tejaskapse1902/python-progress-tracker.git
```

---

### **2️⃣ Install dependencies
```bash
pip install openpyxl
```

---

### **3️⃣ Run the script
```bash
python main.py
```

---

## 📌 Sample Usage
```bash
===== Progress Tracker =====
1. Add Progress
2. View All Progress
3. Exit
Enter choice: 1
Enter Date in (DD-MM-YYYY):
Enter Task: Python Day 9
Enter Status (Done/Pending/Skipped): Done
Enter Notes: Completed Excel Project
```

---

## ✔ Output Example (Terminal)
```bash
('Date', 'Task', 'Status', 'Notes')
('28-12-2025', 'Python Roadmap', 'Done', 'Covered Openpyxl basics')
('28-12-2025', 'Workout', 'Skipped', 'Not feeling well')
```

---

## Screen Shots
![output](/images/1.png)
![output](/images/2.png)
![output](/images/3.png)

---

## 📦 Future Improvements
- Add summary view (count Done/Pending tasks)
- Add color formatting to Excel
- Export weekly report to PDF
- Use GUI with Tkinter

---

## 🧑‍💻 Author
- Tejas Kapse
- ython Developer | Automation Enthusiast
- 🔗 GitHub: https://github.com/tejaskapse1902
- 🔗 LinkedIn: https://www.linkedin.com/in/tejas-kapse/
- 📩 Email: tejaskapse19@gmail.com

---