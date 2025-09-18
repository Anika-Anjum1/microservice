from oauth import *

def get_password_hash(password):
    return pwd_context.hash(password)

def hash_existing_passwords(db: Session):
    users = db.query(User_info).all()
    for user in users:
        
        if not pwd_context.identify(user.password):  
            hashed_password = get_password_hash(user.password)  
            user.password = hashed_password  
            db.commit() 
    print("Passwords updated successfully.")


db = next(get_db())  
hash_existing_passwords(db)
