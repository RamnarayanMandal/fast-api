from fastapi import FastAPI

from controllers.product_controller import router as product_router
from controllers.auth_controller import router as auth_router
from controllers.user_controller import router as user_router

from database.base import Base
from database.database import engine

from core.exceptions import global_exception_handler, sqlalchemy_exception_handler
from sqlalchemy.exc import SQLAlchemyError
from fastapi.security import HTTPBearer

# IMPORTANT: import models so tables register
from models import product, user

Base.metadata.create_all(bind=engine)

app = FastAPI()

security = HTTPBearer()

app.add_exception_handler(Exception, global_exception_handler)
app.add_exception_handler(SQLAlchemyError, sqlalchemy_exception_handler)

app.include_router(product_router, prefix="/api/products")
app.include_router(auth_router, prefix="/api/auth")
app.include_router(user_router, prefix="/api/users")

@app.get("/")
def root():
    return {"message": "Hello Python"}