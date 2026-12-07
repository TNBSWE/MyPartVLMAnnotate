from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Let the browser page (opened from a file or another port) talk to us.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# The "database" for now: one user in memory.
USERS = {"tariq@test.dev": "testpass123"}

class LoginRequest(BaseModel):   # same idea as the team's schemas.py
    email: str
    password: str

@app.post("/api/v1/auth/login")
def login(payload: LoginRequest):
    if USERS.get(payload.email) == payload.password:
        return {"detail": "signed in"}
    raise HTTPException(status_code=401, detail="invalid credentials")
