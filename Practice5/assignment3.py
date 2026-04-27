import json
import csv
import os
import sys
def check_files(target_path):
    print("Checking file...")
    if(os.path.exists(target_path)):
        print("File found: students.csv")
        return True
    else: 
        print("File was not found!")
        sys.exit()
        return False 

def load_data(file_name):
    arr = []
    with open(file_name, mode="r", encoding="utf-8", newline='') as file:
        reader = csv.DictReader(file)
        for i in reader:
            arr.append(i)
    return arr

def preview_data(arr, n=5):
    print("First 5 rows")
    print("------------------------------")
    for i in range(5):
        v1 = arr[i]
        print(f"{v1["student_id"]} | {v1["age"]} | {v1["gender"]} | {v1["country"]} | {v1["GPA"]}")
    print("------------------------------")

def get_top_student(students, n=10):
    valid_students =[]
    for i in students:
        try:
            test = float(i['final_exam_score'])
        except ValueError:
            student_id = i['student_id']
            print(f"Warning: could not convert value for student {student_id} — skipping row.")
            continue 
    sorted_students = sorted(students, key=lambda x: float(x['final_exam_score']), reverse = True)
    print()
    print(f"=== TOP {n} students ===")
    for i in sorted_students[:n]:
        print(f"{i["student_id"]} | {i["age"]} | {i["gender"]} | {i["country"]} | {i["GPA"]}")





dataset_name = "global_university_students_performance_habits_10000.csv"
currdir = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(currdir, dataset_name)
check_files(dataset_path)
try:
    students = load_data(dataset_path)
except FileNotFoundError:
    print(f"Error: File {dataset_path} not found. Please check the filename.")
except Exception as e:
    print(f"General error: {e}")

preview_data(students)
get_top_student(students)
get_top_student(students, 5)

top_scorers = list(filter(lambda x: float(x["final_exam_score"]) > 95, students))
print(f"final_exam_score > 95 : {len( top_scorers)}")
gpa_values = list(map(lambda x: float(x['GPA']), students))
print(f"GPA values (first 5) : {[i for i in gpa_values[:5]]}")
print(f"assignment_score > 90 : {len(gpa_values)}")

try:
    wrong_students = load_data("wrong_file.csv")
except FileNotFoundError:
    print("Error: File 'wrong_file.csv' not found. Please check the filename.")
except Exception as e:
    print(f"General error: {e}")

    