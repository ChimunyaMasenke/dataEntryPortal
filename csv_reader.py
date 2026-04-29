import csv
import os
from csv_db import CSV_FILE

def getAllStudents():
    """
    Reads the students CSV file and returns a list of dictionaries 
    representing all student records.
    """
    students = []
    if not os.path.exists(CSV_FILE):
        return students
    
    with open(CSV_FILE, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
            
    return students
