from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from discount_services import delete_discount

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Nhớ NYC </3")


@app.delete("/discounts/{discount_id}")
def delete(discount_id: int,db: Session = Depends(get_db)):
    return delete_discount(discount_id, db)