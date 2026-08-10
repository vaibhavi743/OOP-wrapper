🧑‍💼 Employee Management System

A simple Python OOP-based Employee Management System that demonstrates the use of classes, inheritance, constructors, method overriding, and menu-driven programming.

The project manages three types of objects:

👤 Person

👨‍💼 Employee

🧑‍💼 Manager

The Employee class inherits from Person, while the Manager class inherits from Employee.

📌 Project Overview

This project is designed to practice and demonstrate important Object-Oriented Programming (OOP) concepts in Python.

Users can create a Person, Employee, or Manager and display their stored details through an interactive menu.

✨ Features

👤 Create a Person

👨‍💼 Create an Employee

🧑‍💼 Create a Manager

📋 Display Person details

📋 Display Employee details

📋 Display Manager details

🔄 Menu-driven interface

❌ Invalid choice handling

🚪 Exit the system

🧠 OOP Concepts Used

1. Classes and Objects

The project uses separate classes to represent different types of people.

2. Inheritance

The project demonstrates multilevel inheritance:

Person
   ↓
Employee
   ↓
Manager

Employee inherits from Person

Manager inherits from Employee

3. Constructor

The __init__() method is used to initialize object attributes such as:

Name

Age

Employee ID

Salary

Department

4. super() Function

The super() function is used to call the constructor of the parent class.

super().__init__(name, age)

5. Method Overriding

Each class has its own show_details() method to display the appropriate information.

6. Instance Attributes

Employee-related information is stored using instance attributes such as:

self.name
self.age
self.employee_id
self.salary
self.department

🛠️ Technologies Used

Python 3

Object-Oriented Programming (OOP)

Classes & Objects

Inheritance

Constructors

Method Overriding

super()

Conditional Statements

while Loop

User Input

📂 Project Structure

Project-5/
│
├── project 5.py
└── README.md

▶️ How to Run

Step 1: Install Python

Make sure Python 3 is installed on your system.

Step 2: Open the Project

Open the project folder in VS Code or another Python-supported editor.

Step 3: Run the Program

Open the terminal and run:

python "project 5.py"

🖥️ Program Menu

When the program starts, it displays:

Choose an operation:
1.Create a person
2.Create an Employee
3.Create a Manager
4.Show Details
5.Exit

The user can select an option according to the required operation.

📋 Example Output

Creating an Employee

Choose an operation:
1.Create a person
2.Create an Employee
3.Create a Manager
4.Show Details
5.Exit

Enter your choice: 2

Enter name: Vaibhavi
Enter age: 21
Enter employee_id: 101
Enter salary: 25000

employee created with name: Vaibhavi, age: 21, Id: 101, and salary:$25000.0.

Displaying Employee Details

choose details to show:
1.Person
2.Employee
3.Manager
