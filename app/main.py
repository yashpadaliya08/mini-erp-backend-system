from fastapi import FastAPI
from app.routers import leave_router, employee_router, auth_router

app = FastAPI()

app.include_router(auth_router.router)
app.include_router(leave_router.router)
app.include_router(employee_router.router)