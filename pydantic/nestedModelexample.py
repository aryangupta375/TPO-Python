from pydantic import BaseModel

class Address(BaseModel):
    city:str
    zip_code:str

class Customer(BaseModel):
    name:str
    address:Address

data = {
    "name":"charlie",
    "address":{"city":"Mumbai", "zip_code":"400001"}

}
Customer=Customer(**data)
print(Customer.address.city)
