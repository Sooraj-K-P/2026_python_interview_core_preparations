from fastapi import FastAPI

app = FastAPI()

@app.get("/async/")
async def asyncdef():
    return("asynnc")