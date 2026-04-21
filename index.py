from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

class User(BaseModel):
    name:str
    age:int
    gender:str

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

usrList=[]

@app.post("/uploadData")
def uploadData(user:User):
    usr={"Name":user.name, "Age":user.age, "Gender":user.gender}
    for i in usrList:
        if(i["Name"] in user.name):
            return f"Already user exist."
    else:
        usrList.append(usr)
        return {"message": f"Upload Successfull!"}

@app.get("/getData")
def getData():
    if usrList:
        return usrList
    return {"message": f"No users found"}