'''
Author: Akash Pawar
Sprint-08
MiniProject: Employee Management System
Desc:
'''

employees = [
    {
        "id": 101,
        "name": "Akash",
        "department": "cs",
        "salary": 15000
    },
    {
        "id": 201,
        "name": "Kiran",
        "department": "Pharma",
        "salary": 25000
    }
]


def add_employee():
    name = input("Enter The Name: ")
    emp_id = int(input("Enter Id: "))
    dept = input("Enter The department name: ")
    salary = int(input("Enter Salary: "))
    user = {"name": name, "id": emp_id, "department": dept, "salary": salary}
    employees.append(user)
    return "User Added successfully"


def view_employee():
    if not employees:
        return "No employees found."
    return employees


def search_employee():
    emp_id = int(input("Enter Employee ID to search: "))
    for employee in employees:
        if employee["id"] == emp_id:
            return employee
    return "Employee not found"


def update_employee():
    emp_id = int(input("Enter Employee ID to update: "))
    for employee in employees:
        if employee["id"] == emp_id:
            employee["name"] = input("Enter new name: ")
            employee["department"] = input("Enter new department: ")
            employee["salary"] = int(input("Enter new salary: "))
            return "Employee updated successfully"
    return "Employee not found"


def delete_employee():
    emp_id = int(input("Enter Employee ID to delete: "))
    for employee in employees:
        if employee["id"] == emp_id:
            employees.remove(employee)
            return "Employee deleted successfully"
    return "Employee not found"


while True:
    print(
        "Employee Management System",
        "\n",
        "1. Add Employee",
        "\n",
        "2. View Employees",
        "\n",
        "3. Search Employee",
        "\n",
        "4. Update Employee",
        "\n",
        "5. Delete Employee",
        "\n",
        "6. Exit",
    )
    choice = int(input("Enter Your Choice: "))
    if choice == 1:
        print(add_employee())
    elif choice == 2:
        print(view_employee())
    elif choice == 3:
        print(search_employee())
    elif choice == 4:
        print(update_employee())
    elif choice == 5:
        print(delete_employee())
    elif choice == 6:
        break
    else:
        print("invalid choice")
 