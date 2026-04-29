import csv
import os
import sys

# Determine the directory where the application is running
if getattr(sys, 'frozen', False):
    # If the application is run as a bundle (via PyInstaller / flet pack)
    application_path = os.path.dirname(sys.executable)
    # On macOS, pyinstaller places the executable in .app/Contents/MacOS/
    if sys.platform == "darwin" and application_path.endswith("MacOS"):
        # Go up 3 levels to place the CSV next to the .app bundle
        application_path = os.path.dirname(os.path.dirname(os.path.dirname(application_path)))
else:
    # If the application is run from a Python script
    application_path = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(application_path, "studentsData.csv")
HEADERS = ["studID", "studName", "studNRC", "phoneNo.", "gender"]

def initDB():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)

def saveStudent(studID: str, studName: str, studNRC: str, phoneNo: str, gender: str) -> tuple[bool, str]:
    """
    Saves a student record to the CSV file.
    Validates that studID and studNRC are unique.
    Returns (True, "Success message") or (False, "Error message").
    """
    initDB()
    
    studID = studID.strip()
    studNRC = studNRC.strip()
    
    # Check for unique identifiers
    with open(CSV_FILE, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row.get("studID", "").strip() == studID:
                return False, f"Student ID '{studID}' already exists!"
            if row.get("studNRC", "").strip() == studNRC:
                return False, f"NRC '{studNRC}' already exists!"
                
    # Save new record
    with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([studID, studName.strip(), studNRC, phoneNo.strip(), gender])
        
    return True, "Successfully saved."

def deleteStudent(studID: str) -> bool:
    """
    Deletes a student record from the CSV file by studID.
    Returns True if deleted, False if not found.
    """
    if not os.path.exists(CSV_FILE):
        return False
    
    rows = []
    deleted = False
    studID = studID.strip()
    
    with open(CSV_FILE, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row.get("studID", "").strip() == studID:
                deleted = True
            else:
                rows.append(row)
                
    if deleted:
        with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=HEADERS)
            writer.writeheader()
            writer.writerows(rows)
            
    return deleted
