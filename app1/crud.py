
from database import *
from model import *
from sqlalchemy.orm import Session
from schema import *
from sqlalchemy import func
from fastapi import FastAPI, Depends,HTTPException

def get_data(db: Session):
    return db.query(User).all()


def post_data(data:Userbase,db:Session=Depends(get_db)):
    
  try:

    last = db.query(func.max(User.id)).scalar()
    new = (last or 0) + 1
    data_dict = data.dict(exclude_unset=True)
    data_dict["id"]=new

    new_item = User(**data_dict)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    response_data = {
            "ID":new_item.id,
            "name": new_item.name,
            "email": new_item.email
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
            existing_item = db.query(User).filter(User.id == id).first()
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