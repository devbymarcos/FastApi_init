from fastapi import FastAPI
from routes import users

app = FastAPI(title="FastAPI App")

app.include_router(users.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)