print("---Python OOP Project: Emplyee Management System---")

class Person:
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





