from fastapi import FastAPI

app = FastAPI()

@app.on_event("startup")
def start_event():
    print('started')

@app.on_event("shutdown")
def stop_event():
    print("stoped")