import json
from student import Student
class Database:
    def __init__(self):
        self.file_path = "data/students.json"
    def save_students(self,students):
        student_data = []
        for student in students:
            student_dict = {
                "Name":student.name,
                "USN":student.usn,
                "Age":student.age,
                "Branch":student.branch,
                "Semester":student.sem,
                "Email":student.email
            }
            student_data.append(student_dict)
            with open(self.file_path,"w") as file:
                json.dump(student_data,file,indent = 4)
    def load_students(self,students):
        students = []
        try:
            with open(self.file_path,"w") as file:
                student_data = json.load(file)
                for data in student_data:
                    student = Student(data)
                    students.append(student)
                    student.name = data["name"]
                    student.usn = data["usn"]
                    student.age = data["age"]
                    student.branch = data["branch"]
                    student.sem = data["sem"]
                    student.email = data["email"]
                    students.append(student)
        except FileNotFoundError:
            print("Database file not found")
        except json.JSONDecodeError:
            print("Database file is empty or contains invalid JSON.")
        return students


