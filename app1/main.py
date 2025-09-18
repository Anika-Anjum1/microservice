from router import *

#Base.metadata.create_all(bind=engine)







if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=True)