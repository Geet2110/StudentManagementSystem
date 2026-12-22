from student import Student
class StudentManagement:
    def __init__(self):
        self.students = []
    def add_student(self):
        new_student = Student()
        for student in self.students:
            if student.usn == new_student.usn:
                print("Student with this USN already exists!")
                return
        self.students.append(new_student)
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
            if student.usn == usn:

                existing_usns = [
                    s.usn for s in self.students if s != student
                ]

                student.update_details(existing_usns)
                return

        print("Student not found!")
    def delete_student(self):
        self.askusn = input("Enter student's USN to delete:").strip().upper()
        for student in self.students:
            if student.usn == self.askusn:
                student.display()
                ans = input("Do you want to delete this record? Y/N").lower()
                if ans == 'y' or ans == "yes":
                    self.students.remove(student)
                    print("Student data deleted successfully")
                else:
                    print("Deletion cancelled")
                break


