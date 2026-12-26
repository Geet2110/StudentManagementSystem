class Student:
    def __init__(self,data = None):
        if data is not None:
            self.name = data["name"]
            self.usn = data["usn"]
            self.age = data["age"]
            self.branch = data["branch"]
            self.sem = data["sem"]
            self.email = data["email"]
        else:
            while True:
                self.name = input("Enter Student's name: ").title().strip()
                if self.name:
                    break
                else:
                    print("Name cannot be empty. Try again.")
            while True:
                self.usn = input("Enter Student's USN: ").upper().strip()
                if self.usn:
                    break
                else:
                    print("USN cannot be empty. Try again.")
            while True:
                try:
                    self.age = int(input("Enter Student's age: "))
                    if self.age > 0:
                        break
                    else:
                        print("Age must be greater than zero.")
                except ValueError:
                    print("Please enter a valid number.")
            while True:
                self.branch = input("Enter Student's Branch: ").upper().strip()
                if self.branch:
                    break
                else:
                    print("Branch cannot be empty. Try again.")
            while True:
                try:
                    self.sem = int(input("Enter Semester: "))
                    if 1 <= self.sem <= 8:
                        break
                    else:
                        print("Semester must be between 1 and 8.")
                except ValueError:
                    print("Please enter a valid number.")
            while True:
                self.email = input("Enter Student's Email: ").strip()
                if self.email and "@" in self.email and "." in self.email:
                    break
                else:
                    print("Please enter a valid email.")
    def display(self):
        print("\n---------- STUDENT DETAILS ----------")
        print("Name:", self.name)
        print("USN:", self.usn)
        print("Age:", self.age)
        print("Branch:", self.branch)
        print("Semester:", self.sem)
        print("Email:", self.email)
        print("-------------------------------------")
    def get_details(self):
        details = {
        "Name": self.name,
        "USN": self.usn,
        "Age": self.age,
        "Branch": self.branch,
        "Semester": self.sem,
        "Email": self.email
        }
        return details
    def update_details(self, existing_usns=None):
        if existing_usns is None:
            existing_usns = []

        while True:
            print("\n========== UPDATE STUDENT DETAILS ==========")
            print("1. Update Name")
            print("2. Update USN")
            print("3. Update Age")
            print("4. Update Branch")
            print("5. Update Semester")
            print("6. Update Email")
            print("7. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if choice == 1:
                while True:
                    name = input("Enter new name: ").strip()

                    if name:
                        self.name = name.title()
                        print("Name updated successfully!")
                        break
                    else:
                        print("Name cannot be empty.")

            elif choice == 2:
                while True:
                    usn = input("Enter new USN: ").strip().upper()

                    if not usn:
                        print("USN cannot be empty.")
                    elif usn in [s.strip().upper() for s in existing_usns]:
                        print("This USN already belongs to another student.")
                    else:
                        self.usn = usn
                        print("USN updated successfully!")
                        break

            elif choice == 3:
                while True:
                    try:
                        age = int(input("Enter new age: "))

                        if age > 0:
                            self.age = age
                            print("Age updated successfully!")
                            break
                        else:
                            print("Age must be greater than zero.")

                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == 4:
                while True:
                    branch = input("Enter new branch: ").strip()

                    if branch:
                        self.branch = branch.upper()
                        print("Branch updated successfully!")
                        break
                    else:
                        print("Branch cannot be empty.")

            elif choice == 5:
                while True:
                    try:
                        sem = int(input("Enter new semester: "))

                        if 1 <= sem <= 8:
                            self.sem = sem
                            print("Semester updated successfully!")
                            break
                        else:
                            print("Semester must be between 1 and 8.")

                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == 6:
                while True:
                    email = input("Enter new email: ").strip()

                    if email and "@" in email and "." in email.split("@")[-1]:
                        self.email = email
                        print("Email updated successfully!")
                        break
                    else:
                        print("Please enter a valid email.")

            elif choice == 7:
                print("Returning to previous menu...")
                break

            else:
                print("Invalid choice. Select between 1 and 7.")

