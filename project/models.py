from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    department: str


# Used for UPDATE operation
class StudentUpdate(BaseModel):
    name: str
    age: int
    department: str 
