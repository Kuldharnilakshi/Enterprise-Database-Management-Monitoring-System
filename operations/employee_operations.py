from database.connection import get_connection


def get_all_employees():

    connection = get_connection()

    if connection:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM employees")

        employees = cursor.fetchall()

        for employee in employees:
            print(employee)

        cursor.close()
        connection.close()


get_all_employees()

def add_employee(name, email, gender, salary, joining_date, dept_id):

    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        query = """
        INSERT INTO employees
        (employee_name, email, gender, salary, joining_date, department_id)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (name, email, gender, salary, joining_date, dept_id)

        try:
            cursor.execute(query, values)
            connection.commit()

            print("Employee Added Successfully!")

        except Exception as e:
            connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()
            connection.close()

def update_salary(employee_id, new_salary):

    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        query = """
        UPDATE employees
        SET salary = %s
        WHERE employee_id = %s
        """

        try:
            cursor.execute(query, (new_salary, employee_id))
            connection.commit()

            print("Salary Updated Successfully!")

        except Exception as e:
            connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()
            connection.close()

def delete_employee(employee_id):

    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        query = """
        DELETE FROM employees
        WHERE employee_id = %s
        """

        try:
            cursor.execute(query, (employee_id,))
            connection.commit()

            print("Employee Deleted Successfully!")

        except Exception as e:
            connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()
            connection.close()