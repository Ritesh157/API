from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {'name': 'Ritesh', 'Age': 30},
    2: {'name': 'Rahul', 'Age': 25},
    3: {'name': 'Roshan', 'Age': 35}
}


class User(BaseModel):
    name:str
    Age: int

@app.put('/user_db/data/v1/update/{user_id}')
def user_update(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {'mesaage': 'user updated succesfully', 'user': user_db[user_id]}
    else:
        return {'message': 'User not found'}
    
@app.delete("/user_db/data/v1/delete/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {'message': "user deleted successfully"}
    else:
        return {'message': 'user not found'}