from pydantic import BaseModel, EmailStr, Field

class product(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0, lt=100, description="Must be greater than zero")
    contact_email: EmailStr

item = product(
    title="laptop",
    price=99.56,
    contact_email="sales@example.com"
)

print(item)
print(item.title)
print(item.price)
print(item.contact_email)