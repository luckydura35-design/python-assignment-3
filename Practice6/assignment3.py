import json
import csv
import os
import sys

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print("File was not found!")
            return False

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        output_dir = os.path.join(os.path.dirname(self.filename), folder)
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students =[]

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, mode="r", encoding="utf-8", newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.students.append(row)
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print(f"Error: File '{os.path.basename(self.filename)}' not found. Please check the filename.")
            sys.exit()

    def preview(self, n=5):
        print("First 5 rows:\n-----------------------------")
        for i in range(min(n, len(self.students))):
            row = self.students[i]
            print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
        print("-----------------------------")


class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        valid_students =[]
        for row in self.students:
            try:
                score = float(row['final_exam_score'])
                valid_students.append(row)
            except ValueError:
                student_id = row['student_id']
                print(f"Warning: could not convert value for student {student_id} — skipping row.")
                continue

        sorted_students = sorted(valid_students, key=lambda x: float(x['final_exam_score']), reverse=True)
        top10 = sorted_students[:10]

        top_10_list =[]
        for i in range(len(top10)):
            student = top10[i]
            top_10_list.append({
                "rank": i + 1,
                "student_id": student["student_id"],
                "country": student["country"],
                "major": student["major"],
                "final_exam_score": float(student["final_exam_score"]),
                "GPA": float(student["GPA"])
            })

        self.result = {
            "analysis": "Top 10 Students by Exam Score",
            "total_students": len(self.students),
            "top_10": top_10_list
        }
        return self.result

    def print_results(self):
        print("-----------------------------")
        print(self.result["analysis"])
        print("-----------------------------")
        for student in self.result["top_10"]:
            print(f"{student['rank']}. {student['student_id']} | {student['country']} | {student['major']} | Score: {student['final_exam_score']} | GPA: {student['GPA']}")
        print("-----------------------------")


class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4)
            print("Result saved to output/result.json")
        except Exception as e:
            print(f"Error saving result: {e}")


if __name__ == '__main__':
    dataset_name = "global_university_students_performance_habits_10000.csv"
    currdir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(currdir, dataset_name)

    fm = FileManager(dataset_path)
    if not fm.check_file():
        print('Stopping program.')
        sys.exit()
    
    fm.create_output_folder()

    dl = DataLoader(dataset_path)
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    output_json_path = os.path.join(currdir, 'output', 'result.json')
    saver = ResultSaver(analyser.result, output_json_path)
    saver.save_json()