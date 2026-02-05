from fastapi import FastAPI,Depends
from helpers import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text

app = FastAPI()

@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))
    return {"db": "conectada", "result": [row[0] for row in result]}