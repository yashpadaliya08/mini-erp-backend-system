from fastapi import APIRouter
from app.database import cur, conn
from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

router = APIRouter()


@router.get("/employees")
def get_employees():

    cur.execute("SELECT * FROM employee")

    rows = cur.fetchall()

    employees = []

    for row in rows:

        employees.append({
            "id": row[0],
            "name": row[1],
            "salary": row[2],
            "bonus": row[3]
        })

    return employees


@router.post("/employees")
def add_employee(name: str, salary: int, password: str):

    hashed_password = pwd_context.hash(password)

    cur.execute(
        """
        INSERT INTO employee (name, salary,password)
        VALUES (%s, %s,%s)
        """,
        (name, salary,hashed_password)
    )

    conn.commit()

    return {
        "message": "Employee added successfully"
    }


@router.put("/employees/{emp_id}")
def update_employee(emp_id: int, salary: int):

    cur.execute(
        """
        UPDATE employee
        SET salary = %s
        WHERE id = %s
        """,
        (salary, emp_id)
    )

    conn.commit()

    return {
        "message": "Employee updated successfully"
    }


@router.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):

    cur.execute(
        """
        DELETE FROM employee
        WHERE id = %s
        """,
        (emp_id,)
    )

    conn.commit()

    return {
        "message": "Employee deleted successfully"
    }