#请求和响应格式

from pydantic import BaseModel,Field,ConfigDict

class UserRegisterRequest(BaseModel):

    username: str = Field(min_length=1, max_length=80)
    email: str = Field(max_length=160)
    password: str = Field(min_length=15, max_length=128)

class LoginRequest(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: str

class LoginResponse(BaseModel):

    access_token: str
    token_type: str = "bearer"
    user: UserResponse