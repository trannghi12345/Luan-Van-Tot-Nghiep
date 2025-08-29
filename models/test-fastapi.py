from fastapi import FastAPI

app = FastAPI() 

# @app.get("/recommend/{user_id}")
# async def recommend(user_id: int):

@app.get("/hello")
async def hello():
    # return "NGHI TRAN"
    return {"message": "Hello, World!"}