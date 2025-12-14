# FastAPi -> Python ka ek modern Web Framework hai.
# Apis Banane Ke Liye Use Krte Hai

# Node.js = Express.js
# Python = FastApi

from fastapi import FastAPI
from pydantic import BaseModel,model_validator
from typing import Optional

app = FastAPI()


@app.get('/')
def read_root():
    return {'message':'Hello World🔥'}

@app.get('/items/{item_id}')
def read_item(item_id:int):
    return {
        "item_id":item_id,
        "desciption":"This is a Sample Item."
    }
    

@app.get('/users/{user_id}/items/{item_id}')
def read_user_item(user_id:int,item_id:int):
    return {
        "user_id":user_id,
        "item_id":item_id,
        "desciption":"This is a Sample Item."
    }
    
# query Parameter
@app.get('/users/')
def read_users(skip:int=0,limit:int=10):
    return {"message": f"Showing {limit} users after skipping {skip} users."}

class Item(BaseModel):
    name:str
    description:str
    price:float
    tax:Optional[float] = None

@app.post('/items/')
def create_item(item:Item):
    print(item)
    return {
        "message":f'Item hai : {item.name} created successfully.'
    }
class User(BaseModel):
    name:str
    email:str
    passord:str
    confirm_password:str
    @model_validator(mode='after')
    def password_match(self):
        if self.passord != self.confirm_password:
            raise ValueError('Password does not match')
        return self

@app.post('/signup/')
def user_create(user:User):
    print('user',user)
    return {
        "message":f'User hai : {user.name} created successfully.'
    }