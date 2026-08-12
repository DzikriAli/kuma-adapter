from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class CreateMonitorRequest(BaseModel):
    name: str
    url: str