from student import Student
from database import Database
class StudentManagement:
    def __init__(self):
        self.database = Database()
        self.students = self.database.load_students()
    def add_student(self):
        new_student = Student()
        print("Existing Students:")
        for student in self.students:
            print(student.usn)
            if student.usn.strip().upper() == new_student.usn.strip().upper():
                print("Student with this USN already exists!")
                return
        print("New USN:",new_student.usn)
        self.students.append(new_student)
        self.database.save_students(self.students)
        print("Student added successfully")
    def view_students(self):
        if len(self.students) == 0:
            print("No students")
        else:
            print(f'\nTotal Students: {len(self.students)}')
            for student in self.students:
                student.display()
    def search_students(self):
        self.askusn = input("Enter USN to search:").upper()
        for student in self.students:
            if student.usn == self.askusn:
                student.display()
                break
        else:
            print("Student not found")
    def update_student(self):
        usn = input("Enter USN of student: ").strip().upper()

        for student in self.students:
            if student.usn.strip().upper() == usn:

                existing_usns = [
                    s.usn for s in self.students if s != student
                ]
                student.update_details(existing_usns)

                self.database.save_students(self.students)

                print("Student details updated successfully!")
                return

    print("Student not found!")
    def delete_student(self):
        askusn = input("Enter student's USN to delete: ").strip().upper()
        for student in self.students:
            if student.usn.strip().upper() == askusn:
                student.display()
                ans = input("Do you want to delete this record? Y/N: ").strip().lower()
                if ans == "y" or ans == "yes":
                    self.students.remove(student)
                    self.database.save_students(self.students)
                    print("Student data deleted successfully!")
                else:
                    print("Deletion cancelled")
                return
        print("Student not found!")

