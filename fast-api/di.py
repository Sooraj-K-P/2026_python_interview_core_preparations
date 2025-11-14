from fastapi import Depends, FastAPI

app = FastAPI()

def ttoken():
    return "auth2-token"

@app.get("/get-token/")
def get_token(token : str =Depends(ttoken)):
    return {"token": token }
