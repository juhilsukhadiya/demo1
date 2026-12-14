class Employee:

    def __init__(self, name="", age=0, emp_id=None, salary=0):
        self.name = name
        self.age = age
        self.__emp_id = emp_id
        self.__salary = float(salary)

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = float(salary)

    def get_emp_id(self):
        return self.__emp_id

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.__emp_id)
        print("Salary:", self.__salary)

    def __del__(self):
        pass
class Manager(Employee):

    def __init__(self, name, age, emp_id, salary, dept):
        super().__init__(name, age, emp_id, salary)
        self.dept = dept

    def display(self):
        super().display()
        print("Department:", self.dept)

class Developer(Employee):

    def __init__(self, name, age, emp_id, salary, language):
        super().__init__(name, age, emp_id, salary)
        self.language = language

    def display(self):
        super().display()
        print("Language:", self.language)

def main():
    person = employee = manager = developer = None

    while True:

        print("\n1.Person  2.Employee  3.Manager")
        print("4.Developer  5.Show Details  6.Exit")

        choice = input("Enter Choice: ")

        if choice in ["1", "2", "3", "4"]:

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))

            if choice == "1":
                person = Employee(name, age)

            else:
                emp_id = input("Enter ID: ")
                salary = float(input("Enter Salary: "))

                if choice == "2":
                    employee = Employee(name, age, emp_id, salary)

                elif choice == "3":
                    dept = input("Enter Department: ")
                    manager = Manager(name, age, emp_id, salary, dept)

                else:
                    lang = input("Enter Language: ")
                    developer = Developer(name, age, emp_id, salary, lang)

            print("Record Created Successfully!")

        elif choice == "5":

            print("1.Person 2.Employee 3.Manager 4.Developer")
            sub = input("Enter Choice: ")

            records = {
                "1": person,
                "2": employee,
                "3": manager,
                "4": developer
            }

            if sub in records and records[sub] is not None:
                records[sub].display()
            else:
                print("Record Not Found!")

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()