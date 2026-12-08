from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from databases.mysql import get_db


app = FastAPI()

@app.get("/")
def home():
    return "Welcome Home"

@app.get("/connect-db")
def connect_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"Message" : "Database connected successfully"}
    
    except Exception as e:
        return {"Message" : "Database connected failed", "error":str(e)}
    

    