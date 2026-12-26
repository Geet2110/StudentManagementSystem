import json
from pathlib import Path
from student import Student
class Database:
    def __init__(self):
        self.file_path = Path(__file__).parent / "data" / "students.json"
    def save_students(self,students):
        student_data = []
        for student in students:
            student_dict = {
                "name":student.name,
                "usn":student.usn,
                "age":student.age,
                "branch":student.branch,
                "sem":student.sem,
                "email":student.email
            }
            student_data.append(student_dict)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.file_path,"w") as file:
            json.dump(student_data,file,indent = 4)
    def load_students(self):
        students = []
        try:
            with open(self.file_path,"r") as file:
                student_data = json.load(file)
                for data in student_data:
                    student = Student(data)
                    students.append(student)
        except FileNotFoundError:
            print("Database file not found")
        except json.JSONDecodeError:
            print("Database file is empty or contains invalid JSON.")
        return students


