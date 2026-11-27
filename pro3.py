
print("Welcome to the Student Data Organizer")

student = []

while True:
    print("""
    1. Add student
    2. Display all students
    3. Update student information
    4. Delete student
    5. Display subjects offered
    6. Exit
    """)

    userinput = int(input("Enter your choice: "))

    if userinput == 1:
        studentid = int(input("Enter student ID: "))
        name = input("Enter student name: ")
        age = int(input("Enter your age: "))
        dob = input("Date of birth (yyyy-mm-dd): ")
        subject = input("Enter subjects (comma-separated): ")

        studentdic = {
            "studentid": studentid,
            "name": name,
            "age": age,
            "dob": dob,
            "subject": subject.split(",")
        }

        student.append(studentdic)
        print("Student added successfully!")

    elif userinput == 2:
        if len(student) == 0:
            print("No students available")
        else:
            for i in student:
                print("Student ID:", i["studentid"])
                print("Name:", i["name"])
                print("Age:", i["age"])
                print("Date of Birth:", i["dob"])
                print("Subjects:", i["subject"])
                print("--------------------")

    elif userinput == 3:
        enterstudentid = int(input("Enter student ID to update: "))

        found = False

        for i in student:
            if i["studentid"] == enterstudentid:
                i["name"] = input("Enter new name: ")
                i["age"] = int(input("Enter new age: "))
                i["dob"] = input("Enter new date of birth: ")

                subject = input("Enter new subjects (comma-separated): ")
                i["subject"] = subject.split(",")

                print("Student information updated successfully!")
                found = True
                break

        if found == False:
            print("Student ID not found")

    elif userinput == 4:
        enterstudentid = int(input("Enter student ID to delete: "))

        found = False

        for i in student:
            if i["studentid"] == enterstudentid:
                student.remove(i)
                print("Student deleted successfully!")
                found = True
                break

        if found == False:
            print("Student ID not found")

    elif userinput == 5:
        if len(student) == 0:
            print("No subjects available")
        else:
            subjects = []

            for i in student:
                for sub in i["subject"]:
                    sub = sub.strip()

                    if sub not in subjects:
                        subjects.append(sub)

            print("Subjects offered:", subjects)

    elif userinput == 6:
        print("Thank you for using Student Data Organizer!")
        break

    else:
        print("Invalid choice. Please try again.")
