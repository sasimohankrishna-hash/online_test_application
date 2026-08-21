# from fastapi import FastAPI
# from sqlmodel import SQLModel
# from app.database import engine

# from app.routers import score, student, test, tutor, user

# app = FastAPI()

# # Create tables immediately
# SQLModel.metadata.create_all(engine)

# app.include_router(user.router)
# app.include_router(tutor.router)
# app.include_router(test.router)
# app.include_router(student.router)
# app.include_router(score.router)

from fastapi import FastAPI
from sqlmodel import SQLModel
from app.database import engine

# ✅ VERY IMPORTANT: Import all models BEFORE create_all
from app.models.user import User
from app.models.tutor import Tutor
from app.models.student import Student
from app.models.test import Test
from app.models.score import Score

from app.routers import score, student, test, tutor, user

app = FastAPI()

# ✅ Now tables will be created correctly
SQLModel.metadata.create_all(engine)

app.include_router(user.router)
app.include_router(tutor.router)
app.include_router(test.router)
app.include_router(student.router)
app.include_router(score.router)
