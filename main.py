from fastapi import FastAPI,HTTPException
from models import Employee, Promotion
from schema import EmployeeCreate, PromotionCreate
from mongoengine import connect, LongField

connect(
    db="employeedb",
    host="mongodb+srv://admin:admin@cluster0.teul3as.mongodb.net/?appName=Cluster0"
)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World update"}

@app.put("/employee")
def update_employee(employee: EmployeeCreate):
    emp = Employee.objects(ID=employee.ID).first()
    if emp is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    e = Employee(**employee.model_dump())
    e.save()
    return {"status": "success", "id": e.ID}

