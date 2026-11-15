from fastapi import FastAPI

app=FastAPI(title="BirthdayMessaing API")

@app.get("/")
def home():
    return{
        "you are welcome to Birthday messaging"
    }

@app.get("/student-id/{id}/")
def get_student_id(id:int):
    return{
        f"your id is {id},welcome to birthdaymessaging"
    }

@app.get('/name-of-student/{name}/')
def get_name_of_student(name:str):
    return{
        f"your username is {name},welcome to birthday messaging"
    }


@app.get('/department/{name}/{department}/')
def get_department(name:str,department:str):
    return{
        f"hello {name} welcome to {department} department"
    }