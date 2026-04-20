from fastapi import FastAPI
from pydantic import BaseModel

class User(BaseModel):
    name:str
    age:int
    gender:str

app=FastAPI()

usrList=[]

@app.post("/uploadData")
def uploadData(user:User):
    usr={"Name":user.name, "Age":user.age, "Gender":user.gender}
    usrList.append(usr)
    return {"message": f"Hi {user.name}\n Upload Successfull!"}

@app.get("/getData")
def getData():
    if usrList:
        return usrList
    return {"message": f"No users found"}