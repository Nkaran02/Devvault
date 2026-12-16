#Creating the Home and Basic db connection to check manually engpoints

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from databases.mysql import get_db
from databases.mongo import get_mongo_db, close_mongo_db

home_router = APIRouter(
    prefix="/health",
    tags=["Health Check"]
)


@home_router.get("/home")
def home():
    return "Welcome Home"


@home_router.get("/connect-db")
def connect_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"Message" : "Database connected successfully"}
    
    except Exception as e:
        return {"Message" : "Database connected failed", "error":str(e)}



@home_router.get("/connect-mongo")
def connecte_mongo(db:Session = Depends(get_mongo_db)):
    try:
        db.command("ping")

        return{
            "message" : "MongoDB connected Successfully",
            "database" : db.name
        }

    except Exception as e:
        return{
            "message": "MongoDB connection failed!!!",
            "error":str(e)
        }