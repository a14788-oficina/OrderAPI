from pydantic import BaseModel
from typing import Optional

class UserSchema(BaseModel):
    name: str
    email:str
    password:str
    active: Optional[bool]
    admin: Optional[bool]

    # Conectar o shema ao SQL
    class Config:
        from_attributes = True

class Ordershema (BaseModel):
    user_id: int

    class Config :
        from_attributes = True