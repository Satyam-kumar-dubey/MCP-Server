import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
import jwt
from datetime import datetime,timedelta

app = FastAPI(title="FastAPI-Server")

JWT_SECRET_KEY = "867a1cee-b8e2-411c-8b95-50694dd3e1ee"
JWT_ALGO = "HS256"
JWT_EXPIRE_HOURS = 1
JWT_ISSUER = "http://localhost:8001"
JWT_AUDIENCE = "my-mcp-server"


class TokenRequest(BaseModel):
    user_id : str
    email : str
    password : str
    
    
class TokenResponse(BaseModel):
    access_token : str
    expires_at : int
    
    
@app.post("/token", response_model=TokenResponse)
def token_generator(req:TokenRequest):
    now = datetime.now()
    exp = now + timedelta(hours=JWT_EXPIRE_HOURS)
    
    payload = {
        "sub" : req.user_id,
        "email" : req.email,
        "exp" : exp,
        "iat" : now,
        "iss" : JWT_ISSUER,
        "aud" : JWT_AUDIENCE
    }
    
    token = jwt.encode(payload,JWT_SECRET_KEY, algorithm=JWT_ALGO)
    return TokenResponse(access_token=token,expires_at=JWT_EXPIRE_HOURS)


@app.get("/health")
def health():
    return {"status":"ok"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)