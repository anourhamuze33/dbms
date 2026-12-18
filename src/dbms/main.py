from fastapi import FastAPI
from dbms.users.routers import router as user_router
from dbms.roles.routers import router as role_router

app = FastAPI(
    title="FinBank Solutions API",
    description="Digital Banking Management System",
    version="1.0.0"
)

app.include_router(user_router)
app.include_router(role_router)