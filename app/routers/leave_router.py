from fastapi import APIRouter
from app.database import cur, conn
from app.schemas.leave_schema import LeaveRequest
from app.routers.auth_router import verify_token,admin_or_manager
from fastapi import Depends
from pydantic import BaseModel

class LeaveRequest(BaseModel):
    reason: str


router = APIRouter()

@router.post("/leave")
def apply_leave(leave: LeaveRequest, user=Depends(verify_token)):
    employee_id = user["user_id"]

    cur.execute(
        """
        INSERT INTO leave_request
        (employee_id, reason, status)
        VALUES (%s,%s,%s)
        """,
        (employee_id,leave.reason,"Pending")
    )

    conn.commit()


    return {
        "message": "Leave request submitted successfully"
    }

@router.get("/leave")
def get_leave_requests():

    cur.execute(
        """
        SELECT 
        leave_request.id,
        employee.name,
        leave_request.reason,
        leave_request.status
        FROM leave_request
        JOIN employee
        ON leave_request.employee_id = employee.id
        """
    )
    rows = cur.fetchall()
    leave_requests = []

    for row in rows:
        leave_requests.append({
            "id": row[0],
            "employee_name": row[1],
            "reason": row[2],
            "status": row[3]
        })
    return leave_requests

@router.put("/leave/{leave_id}/approve")
def approve_leave(leave_id: int, user=Depends(verify_token)):
    admin_or_manager(user)
    cur.execute(
        """
        UPDATE leave_request
        SET status = %s
        Where id = %s
        """,
        ("Approved",leave_id)
    )
    conn.commit()
    return{
        "message": "Leave approved successfully"
    }

@router.put("/leave/{leave_id}/reject")
def reject_leave(leave_id: int, user=Depends(verify_token)):
    admin_or_manager(user)
    cur.execute(
        """
        UPDATE leave_request
        SET status = %s
        Where id = %s
        """,
        ("Rejected",leave_id)
    )
    conn.commit()
    return{
        "message": "Leave rejected successfully"
    }
@router.get("/my-leaves")
def my_leaves(user=Depends(verify_token)):

    employee_id= user["user_id"]

    cur.execute(
        """
        SELECT 
        leave_request.id,
        leave_request.reason,
        leave_request.status
        FROM leave_request
        WHERE employee_id = %s
        """,
        (employee_id,)
    )

    rows = cur.fetchall()
    leaves = []

    for row in rows:
        leaves.append({
            "leave_id": row[0],
            "reason": row[1],
            "status": row[2]
        })

    return leaves

@router.get("/all-leaves")
def all_leaves(user=Depends(verify_token)):

    admin_or_manager(user)

    cur.execute(
        """
        SELECT
            leave_request.id,
            employee.name,
            leave_request.reason,
            leave_request.status
        FROM leave_request
        JOIN employee
        ON leave_request.employee_id = employee.id
        """
    )

    rows = cur.fetchall()

    leaves = []

    for row in rows:

        leaves.append({
            "leave_id": row[0],
            "employee_name": row[1],
            "reason": row[2],
            "status": row[3]
        })

    return leaves