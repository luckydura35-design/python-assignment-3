import os 
import csv
import json
import sys

# ================= D1 =================

curr_dir = os.path.dirname(os.path.abspath(__file__))
dataset_name = "global_university_students_performance_habits_10000.csv" 
dataset_path = os.path.join(curr_dir, dataset_name)

print("Checking file...")
if not os.path.exists(dataset_path):
    print(f"Error: {dataset_path} not found. Please download the file from LMS.")
    sys.exit()
else:
    print(f"File found: {dataset_path}")

print("Checking output folder...")
output_path = os.path.join(curr_dir, "output")
if not os.path.exists(output_path):
    os.makedirs("output")
    print("Output folder created: output/")
else:
    print("Output folder already exists: output/")

# ================= D1 =================

# ================= D2 =================

students = []

with open(dataset_path, mode = 'r', encoding = 'utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader: 
        students.append(row)    

for row in students[:5]:
    print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")

# ================= D2 =================

# ================= D3 =================

sortedStudents = sorted(students, key=lambda x: float(x['final_exam_score']), reverse = True)
for i in range(len(sortedStudents[:10])):
    student = sortedStudents[i]
    rank = i+1
    student_id = student['student_id']
    student_country = student['country']
    student_major = student['major']
    studen_score = float(student['final_exam_score'])
    student_GPA = student['GPA']

    print(f"{rank}: {student_id} | {student_country} | {student_major} | {studen_score} | {student_GPA}")

# ================= D3 =================

# ================= D4 =================

top_10_students = []
for i in range(10):
    student = sortedStudents[i]
    top_10_students.append({
        "rank": i + 1,
        "student_id": student["student_id"],
        "country": student["country"],
        "major": student["major"],
        "final_exam_score": float(student["final_exam_score"]),
        "GPA": float(student["GPA"])
    })

result = {
    "analysis" : "Top 10 students by ExamScore",
    "total_students": len(students),
    "top_10": top_10_students
}

with open("output/result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4)
    
print("==============================")
print("ANALYSIS RESULT")
print("==============================")
print(f"Analysis : {result['analysis']}")
print(f"Total students : {result['total_students']}")
print("Top 10 saved to output/result.json")
print("==============================")
print("Result saved to output/result.json")

