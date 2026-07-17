from fastapi import FastAPI
from models import Product
app=FastAPI()
@app.get("/")
def sample():
    return "hello world"
products=[
    Product(1,"phone","asus",99,2),
    Product(2,"laptop","hp",999,3)
]
@app.get("/products")
def get_all_products():
    return products