
from database.connection import get_connection

from operations.employee_operations import (
    get_all_employees,
    add_employee,
    update_salary,
    delete_employee
)


def main():

    while True:

        print("\n===== ENTERPRISE DATABASE MANAGER =====")
        print("1. View All Employees")
        print("2. Add Employee")
        print("3. Update Employee Salary")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            get_all_employees()

        elif choice == '2':
            name = input("Enter employee name: ")
            email = input("Enter email: ")
            gender = input("Enter gender: ")
            salary = float(input("Enter salary: "))
            joining_date = input("Enter joining date (YYYY-MM-DD): ")
            dept_id = int(input("Enter department ID: "))

            add_employee(
                name, email, gender,
                salary, joining_date, dept_id
            )

        elif choice == '3':
            emp_id = int(input("Enter employee ID: "))
            salary = float(input("Enter new salary: "))

            update_salary(emp_id, salary)

        elif choice == '4':
            emp_id = int(input("Enter employee ID: "))
            delete_employee(emp_id)

        elif choice == '5':
            print("Exiting Application...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
