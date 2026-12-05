from pydantic import BaseModel , EmailStr
from typing import Optional

class User(BaseModel):
    age:int
    email:EmailStr
    is_active: bool=True
    nickname: Optional[str]=None
    
user_data ={
    'age':'26',
    'email': 'john@example.com',
    'is_active':'true'
}
user = User(**user_data)
print(user.email)
print(user.model_dump)