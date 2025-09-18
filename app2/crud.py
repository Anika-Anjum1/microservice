
from database import *
from model import *
from sqlalchemy.orm import Session
from schema import *
from sqlalchemy import func
from fastapi import FastAPI, Depends,HTTPException

def get_data(db: Session):
    return db.query(Payment).all()


def post_data(data:paybase,db:Session=Depends(get_db)):
    
  try:

    last = db.query(func.max(Payment.id)).scalar()
    new = (last or 0) + 1
    data_dict = data.dict(exclude_unset=True)
    data_dict["id"]=new

    new_item = Payment(**data_dict)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    response_data = {
            "ID":new_item.id,
            "user_id": new_item.user_id,
            "amount": new_item.amount,
            "status":new_item.status
        }

    return {
            "status": 200,
            "message": f"Data with id {new_item.id} has been added successfully",
            "data_list": response_data
        }

  except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred: {str(e)}"
        )
  


def delete_entry(id:int,db:Session=Depends(get_db)):
    try:
            existing_item = db.query(Payment).filter(Payment.id == id).first()
            if not existing_item:
        
              return {
                "status":404,
                "message":"User not found",
                "datalist":None
              }
            
            db.delete(existing_item)
            db.commit()
            
            return {
             "status":200,
             "message":f"User with ID {id} successfully deleted",
             "data_list":None
        
            }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred: {str(e)}"
        )