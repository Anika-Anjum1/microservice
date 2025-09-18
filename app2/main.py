from router import *
#Base.metadata.create_all(bind=engine)







if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app1, host="0.0.0.0", port=8002, reload=True)