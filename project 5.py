print("---Python OOP Project: Emplyee Management System---")

class Person:
    """Represents a basic person with a name and age."""
    def __init__(self, name, age):
        """Initialize a person."""
        self.name = name
        self.age = age

    def display(self):
        """Display person details."""
        print("\nPerson Details:")
        print("Name:", self.name)
        print("Age:", self.age)


class Employee:
    """Base class for employee records."""
    def __init__(self, *args, **kwargs):
        """Initialize an employee using flexible arguments.

        Supports two forms to demonstrate constructor overloading:
        Employee(name, age)
        Employee(employee_id, name, age, salary)
        """
        self.__employee_id = None
        self.name = None
        self.age = None
        self.__salary = 0.0

        if len(args) == 2:
            self.name, self.age = args
        elif len(args) == 4:
            self.__employee_id, self.name, self.age, self.__salary = args
            self.__salary = float(self.__salary)
        elif kwargs:
            self.__employee_id = kwargs.get("employee_id")
            self.name = kwargs.get("name")
            self.age = kwargs.get("age")
            self.__salary = float(kwargs.get("salary", 0.0))
        elif args:
            raise ValueError("Use 2 or 4 arguments to create an Employee.")

    @property
    def employee_id(self):
        """Return the employee ID."""
        return self.__employee_id

    @employee_id.setter
    def employee_id(self, value):
        """Set the employee ID."""
        self.__employee_id = value

    @property
    def salary(self):
        """Return the employee salary."""
        return self.__salary

    @salary.setter
    def salary(self, value):
        """Set the employee salary."""
        value = float(value)
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = value

    def display(self):
        """Display employee details."""
        print("\nEmployee Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Salary: ${:.1f}".format(self.salary))

    def __del__(self):
        """Release employee object resources."""
        pass


class Manager(Employee):
    """Represents a manager and extends Employee with a department."""

    def __init__(self, employee_id, name, age, salary, department):
        """Initialize a manager."""
        super().__init__(employee_id, name, age, salary)
        self.department = department

    def display(self):
        """Display manager details including department."""
        print("\nManager Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Salary: ${:.1f}".format(self.salary))
        print("Department:", self.department)


class Developer(Employee):
    """Represents a developer and extends Employee with a programming language."""

    def __init__(self, employee_id, name, age, salary, programming_language):
        """Initialize a developer."""
        super().__init__(employee_id, name, age, salary)
        self.programming_language = programming_language

    def display(self):
        """Display developer details including programming language."""
        print("\nDeveloper Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Salary: ${:.1f}".format(self.salary))
        print("Programming Language:", self.programming_language)


def show_menu():
    """Display the main menu."""
    print("\n--- Python OOP Project: Employee Management System ---")
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Create a Developer")
    print("5. Show Details")
    print("6. Update Employee")
    print("7. Remove Employee")
    print("8. Check Inheritance")
    print("9. Exit")


def get_employee(employees, employee_id):
    """Return an employee by ID, or None if not found."""
    return employees.get(str(employee_id))


def main():
    """Run the menu-driven Employee Management System."""
    employees = {}
    person = None

    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            name = input("\nEnter Name: ").strip()
            age = int(input("Enter Age: "))
            person = Person(name, age)
            print(f"\nPerson created with name: {name} and age: {age}.")

        elif choice == "2":
            name = input("\nEnter Name: ").strip()
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: "))

            employee = Employee(employee_id, name, age, salary)
            employees[employee_id] = employee

            print(
                f"\nEmployee created with name: {name}, age: {age}, "
                f"ID: {employee_id}, and salary: ${salary:.1f}."
            )

        elif choice == "3":
            name = input("\nEnter Name: ").strip()
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ").strip()

            manager = Manager(employee_id, name, age, salary, department)
            employees[employee_id] = manager

            print(
                f"\nManager created with name: {name}, age: {age}, "
                f"ID: {employee_id}, salary: ${salary:.1f}, "
                f"and department: {department}."
            )

        elif choice == "4":
            name = input("\nEnter Name: ").strip()
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: "))
            programming_language = input("Enter Programming Language: ").strip()

            developer = Developer(
                employee_id, name, age, salary, programming_language
            )
            employees[employee_id] = developer

            print(
                f"\nDeveloper created with name: {name}, age: {age}, "
                f"ID: {employee_id}, salary: ${salary:.1f}, "
                f"and programming language: {programming_language}."
            )

        elif choice == "5":
            print("\nChoose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")
            print("4. Developer")

            detail_choice = input("Enter your choice: ").strip()

            if detail_choice == "1":
                if person is not None:
                    person.display()
                else:
                    print("\nPerson has not been created yet.")

            elif detail_choice in ("2", "3", "4"):
                employee_id = input("Enter Employee ID: ").strip()
                selected = get_employee(employees, employee_id)

                if selected is None:
                    print("\nEmployee not found.")
                elif detail_choice == "2" and type(selected) is Employee:
                    selected.display()
                elif detail_choice == "3" and isinstance(selected, Manager):
                    selected.display()
                elif detail_choice == "4" and isinstance(selected, Developer):
                    selected.display()
                else:
                    print("\nSelected employee type does not match.")

            else:
                print("\nInvalid choice.")

        elif choice == "6":
            employee_id = input("\nEnter Employee ID to update: ").strip()
            employee = get_employee(employees, employee_id)

            if employee is None:
                print("\nEmployee not found.")
            else:
                print("\nUpdate options:")
                print("1. Update Salary")
                print("2. Update Employee ID")

                update_choice = input("Enter your choice: ").strip()

                if update_choice == "1":
                    new_salary = float(input("Enter New Salary: "))
                    try:
                        employee.salary = new_salary
                        print("\nSalary updated successfully.")
                    except ValueError as error:
                        print(f"\nError: {error}")

                elif update_choice == "2":
                    new_id = input("Enter New Employee ID: ").strip()
                    if new_id in employees and new_id != employee_id:
                        print("\nThat Employee ID already exists.")
                    else:
                        employee.employee_id = new_id
                        employees.pop(employee_id)
                        employees[new_id] = employee
                        print("\nEmployee ID updated successfully.")
                else:
                    print("\nInvalid choice.")

        elif choice == "7":
            employee_id = input("\nEnter Employee ID to remove: ").strip()

            if employee_id in employees:
                employees.pop(employee_id)
                print("\nEmployee removed successfully.")
            else:
                print("\nEmployee not found.")

        elif choice == "8":
            print("\nInheritance Check:")
            print("Manager is subclass of Employee:",
                  issubclass(Manager, Employee))
            print("Developer is subclass of Employee:",
                  issubclass(Developer, Employee))

        elif choice == "9":
            print("\nExiting the system. All resources have been freed.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def show_details(self):
        print("\nPerson Details:")
        print("Name:",self.name)
        print("Age:",self.age)

class Employee(Person):
    def __init__(self,name,age,employee_id,salary):
        super().__init__(name,age)
        self.employee_id = employee_id
        self.salary = salary

    def show_details(self):
        print("\nEmployee details:")
        print("name: ",self.name)
        print("Age: ",self.age)
        print("employee_id: ",self.employee_id)
        print("salary: ",self.salary)

class Manager(Employee):
    def __init__(self,name,age,employee_id,salary,department):
         super().__init__(name,age,employee_id,salary)
         self.department = department

    def show_details(self):
        print("\nManager details:")
        print("Name:",self.name)
        print("Age:",self.age)
        print("Employee_id:",self.employee_id)
        print("Salary:",self.salary)
        print("Department:",self.department)

#Person = None
#Employee = None
#Manager = None

while True:

    print("\nChoose an operation:")
    print("1.Create a person")
    print("2.Create an Employee")
    print("3.Create a Manager")
    print("4.Show Details")
    print("5.Exit")

    choice = input("\nEnter your choice: ")
    if choice == "1":

        name = input("\nEnter name: ")
        age = int(input("\nEnter age: "))
        
        Person = Person(name,age)

        print("\n person created with name:",name,"and age:",age)

    elif choice == "2":

        name = input("\nEnter name: ")
        age = int(input("\nEnter age: "))
        employee_id = int(input("\nEnter employee_id: "))
        salary = float(input("\nEnter salary: "))
        
        employee = Employee(name,age,employee_id,salary)
        
        print("\n employee created with name:",
        name,
        ",age:",
        age,
        ",Id:",
        employee_id,
        ",and salary:${:.1f}.".format(salary)
        )

    
    elif choice == "3":

        name = input("\nEnter name: ")
        age = int(input("\nEnter age: "))
        employee_id = int(input("\nEnter employee_id: "))
        salary = float(input("\nEnter salary: "))
        department =input("\nEnter department:")

        Manager = Manager(name,age,employee_id,salary,department)
        
        print("\nmanager created with name:",
        name,
        ",age:",
        age,
        ",Id:",
        employee_id,
        ",salary:${:.1f}.".format(salary,department)
        )
    
    elif choice == "4":
        print("\nchoose details to show:")
        print("1.Person")
        print("2.Employee")
        print("3.Manager")
        
        detail_choice = input("Enter your choice:")

        if detail_choice == "1":
            if Person is not None:
                Person.show_details()
            else:
                print("\nperson has not been created yet.")

        elif detail_choice == "2":

            if employee is not None:
                employee.show_details()
            else:
                print("\nEmployee has not been created yet.")
            
        elif detail_choice == "3":
            if Manager is not None:
                Manager.show_details()
            else:
                print("\nmanager has not been created yet.")
            
        else:
            print("Invalid choice.")

    elif choice == "5":
        print("\nExiting the system.All resourse have been freed.")
        print("Goodbye!!")    
        break
    else:
        print("\nInvalid choice.please try again")    





