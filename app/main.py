from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

app = FastAPI()



@app.post("/users", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(
        username=user.username,
        password=user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.get("/users", response_model=list[schemas.UserResponse])
def get_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users

# update
@app.put("/users/{user_id}", response_model=schemas.UserResponse)
def update_user(
    user_id: int,
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(models.User).filter(models.User.id == user_id).first()

    if not existing_user:
        return {"error": "User not found"}

    existing_user.username = user.username
    existing_user.password = user.password

    db.commit()
    db.refresh(existing_user)

    return existing_user


# Purpose of each file (not the code inside)
# File	What to remember
# main.py	App entry point
# database.py	DB connection + Base
# models.py	Tables & relationships
# schemas.py	Request/response validation
# deps.py	Shared dependencies
# auth.py	Passwords & JWT