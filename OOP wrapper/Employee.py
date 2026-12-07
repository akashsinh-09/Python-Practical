
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("\n===== Person Details =====")
        print("Name:", self.name)
        print("Age :", self.age)


class Employee(Person):
    def __init__(self, name, age, employee_id=None, salary=0):
        super().__init__(name, age)
        self.__emp_id = employee_id
        self.__salary = salary

    def get_emp(self):
        return self.__emp_id

    def set_emp(self, employee_id):
        if employee_id:
            self.__emp_id = employee_id
        else:
            print("Please enter a valid Employee ID!")

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
            print("Salary updated successfully!")
        else:
            print("Please enter a valid salary!")

    def display(self):
        print("\n===== Employee Details =====")
        print("Employee ID:", self.get_emp())
        print("Name       :", self.name)
        print("Age        :", self.age)
        print("Salary     :", self.get_salary())

    def __del__(self):
        pass


class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department :", self.department)


class Developer(Employee):
    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print("Programming Language:", self.programming_language)


persons = []
employees = {}

print("--- Python OOP Project: Employee Management System ---")

while True:
    print("\nChoose an Operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Create a Developer")
    print("5. Show Details")
    print("6. Exit")

    choice = int(input("Please Enter your choice: "))

    match choice:
        
        case 1:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))

            person = Person(name, age)
            persons.append(person)

            print(f"\nPerson created with name:  {name} and age: {30}")

        case 2:
            
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))

            if employee_id in employees:
                print("Employee ID already exists!")
            else:
                employee = Employee(name, age, employee_id, salary)
                employees[employee_id] = employee
                
            print(f"\nEmployee created with name:  {name} age: {30}, ID:{employee_id} and salary:{salary}")

        case 3:
            
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")

            if employee_id in employees:
                print("Employee ID already exists!")
            else:
                manager = Manager(name, age, employee_id, salary, department)
                employees[employee_id] = manager
    
            print(f"\nManager created with name:  {name} age: {30}, ID:{employee_id},salary:{salary} and department:{department}")

        case 4:
            
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            programming_language = input("Enter Programming Language: ")

            if employee_id in employees:
                print("Employee ID already exists!")
            else:
                developer = Developer(name, age, employee_id, salary, programming_language)
                employees[employee_id] = developer

                print("\nDeveloper created successfully!")
                developer.display()
                
        case 5:
            print("\n1. Show All Persons")
            print("2. Show All Employees")
            print("3. Search Employee")

            sub_choice = int(input("Enter your choice: "))

            match sub_choice:
                case 1:
                    if len(persons) == 0:
                        print("No persons found!")
                    else:
                        for person in persons:
                            person.display()

                case 2:
                    if len(employees) == 0:
                        print("No employees found!")
                    else:
                        for employee in employees.values():
                            employee.display()

                case 3:
                    employee_id = input("Enter Employee ID: ")

                    if employee_id in employees:
                        employees[employee_id].display()
                    else:
                        print("Employee not found!")

                case _:
                    print("Invalid choice!")
    
        case 6:
            print("Exiting the system. All resource have been freed.")
            break

        case _:
            print("Invalid choice!")
