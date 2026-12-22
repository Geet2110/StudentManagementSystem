from management import StudentManagement
system = StudentManagement()
def main_menu():
    while (True):
        print("1.Add Student \n2.View All Students \n3.Search Student \n4.Update Student \n5.Delete Student \n6.Exit\n")
        choice = input("Enter your choice:").strip()
        if choice == "1":
            system.add_student()
        elif choice == "2":
            system.view_students()
        elif choice =="3":
            system.search_students()
        elif choice == "4":
            system.update_student()
        elif choice == "5":
            system.delete_student()
        elif choice == "6":
            break
        else:
            print("Enter suitable value")
main_menu()
