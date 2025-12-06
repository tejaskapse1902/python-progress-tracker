from openpyxl import Workbook, load_workbook
from datetime import datetime
import os

FILE = "progress_sheet.xlsx"

def create_file():
    if not os.path.exists(FILE):
        wb = Workbook()
        sheet = wb.active
        sheet.title = "Progress"
        sheet.append(['Date', 'Task', 'Status', 'Notes'])
        wb.save(FILE)
        print(f"Created: {FILE}")

def add_progress():
    date_input = input("Enter Date in (DD-MM-YYYY) :").strip()
    task = input("Enter Task :")
    status = input("Enter Status (Done/Pending/Skipped) :").strip().title()
    if status not in ['Done', 'Pending', 'Skipped']:
        print("Invalid Status! Use Done, Pending, or Skipped")
        return
    notes = input("Enter Notes :")

    wb = load_workbook(FILE)
    sheet = wb.active
    sheet.append([date_input, task, status, notes])
    wb.save(FILE)
    print("Progress Added Successfully!")

def view_progress():
    wb = load_workbook(FILE)
    sheet = wb.active
    print("\n=== All Progress Entries ===")
    first = True
    for row in sheet.iter_rows(values_only=True):
        if first:
            print(row)  # header
            first = False
            continue
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")

def menu():
    create_file()
    while True:
        print("\n===== Progress Tracker =====")
        print("1. Add Progress")
        print("2. View All Progress")
        print("3. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_progress()
        elif choice == "2":
            view_progress()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
