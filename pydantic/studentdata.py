from pydantic import BaseModel, EmailStr, Field

class Address(BaseModel):
    city: str
    pincode: str

class Student(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(ge=18)
    address: Address

data = {
    "name": input("Enter name: "),
    "email": input("Enter email: "),
    "age": int(input("Enter age: ")),
    "address": {
        "city": input("Enter city: "),
        "pincode": input("Enter pincode: ")
    }
}

try:
    student = Student(**data)

    print("\nRegistration successful!")
    print(student.model_dump())

    print(student.name)
    print(student.address.city)

except Exception as e:
    print("Validation Error:", e)