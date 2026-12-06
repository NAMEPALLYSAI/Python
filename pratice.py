from fastapi import FastAPI

stud=FastAPI()

@stud.get("/student")

def Details():
    d=[
        {'id':1,'Name':"Sai",'Age':21,'Grp':"119r"},
        {'id':2,'Name':"Krushith",'Age':23,'Grp':"129r"},
        {'id':3,'Name':"varshith",'Age':20,'Grp':"103r"},
        {'id':4,'Name':"jayanth",'Age':24,'Grp':"122r"},
        {'id':5,'Name':"Pavan",'Age':22,'Grp':"199r"}
    ]
    return d

@stud.get("/Result")

def student_results():
    r=[
        {'Sai':"Pass"},
        {'Krushith':"Pass"},
        {'Varshith':"Fail"},
        {'Jayanth':"Pass"},
        {'Pavan':"Fail"}
    ]
    return r
@stud.get("/id/{id}")
def by_id(id:int):
    d=Details()
    return d[id-1]