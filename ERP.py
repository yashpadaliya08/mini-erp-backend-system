import psycopg2


class Employee:

    def __init__(self, emp_id, name, salary):
        self.id = emp_id
        self.name = name
        self.salary = salary

    def calculate_bonus(self):

        if self.salary < 15000:
            return 0

        elif self.salary > 40000:
            return self.salary * 0.20

        elif self.salary > 25000:
            return self.salary * 0.15

        elif self.salary > 20000:
            return self.salary * 0.10

        return self.salary * 0.05

    def display(self):

        bonus = self.calculate_bonus()

        print(
            f"ID: {self.id} | "
            f"Name: {self.name} | "
            f"Salary: {self.salary} | "
            f"Bonus: {bonus}"
        )


def add_employee(cur, name, salary):

    cur.execute(
        """
        INSERT INTO employee (name, salary)
        VALUES (%s, %s)
        """,
        (name, salary)
    )


def update_employee(cur, emp_id, new_salary):

    cur.execute(
        """
        UPDATE employee
        SET salary = %s
        WHERE id = %s
        """,
        (new_salary, emp_id)
    )


def delete_employee(cur, emp_id):

    cur.execute(
        """
        DELETE FROM employee
        WHERE id = %s
        """,
        (emp_id,)
    )


def search_employee(cur, name):

    cur.execute(
        """
        SELECT * FROM employee
        WHERE name = %s
        """,
        (name,)
    )

    return cur.fetchall()


def view_employees(cur):

    cur.execute("SELECT * FROM employee")

    rows = cur.fetchall()

    employees = []

    for row in rows:

        emp = Employee(
            row[0],
            row[1],
            row[2]
        )

        employees.append(emp)

    return employees




conn = psycopg2.connect(
    host="localhost",
    database="erp_db",
    user="postgres",
    password="admin"
)

cur = conn.cursor()


while True:

    print("\n===== ERP MENU =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee Salary")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter choice: ")

    # ADD EMPLOYEE
    if choice == "1":
        name = input("Enter employee name: ")
        salary = int(input("Enter salary: "))
        add_employee(cur, name, salary)
        conn.commit()
        print("Employee added successfully")

    # VIEW EMPLOYEES
    elif choice == "2":
        employees = view_employees(cur)
        for emp in employees:
            emp.display()

    # SEARCH EMPLOYEE
    elif choice == "3":
        name = input("Enter employee name: ")
        result = search_employee(cur, name)
        print(result)

    # UPDATE EMPLOYEE
    elif choice == "4":
        emp_id = int(input("Enter employee id: "))
        salary = int(input("Enter new salary: "))
        update_employee(cur, emp_id, salary)
        conn.commit()
        print("Salary updated successfully")

      # DELETE EMPLOYEE
    elif choice == "5":
        emp_id = int(input("Enter employee id: "))
        delete_employee(cur, emp_id)
        conn.commit()
        print("Employee deleted successfully")

    # EXIT
    elif choice == "6":
        print("Exiting ERP System...")
        break

    else:
        print("Invalid choice")


cur.close()
conn.close()