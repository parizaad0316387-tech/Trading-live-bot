
from fastapi import FastAPI
from pydantic import BaseModel
from binance.client import Client

app = FastAPI()

class Login(BaseModel):
    username: str
    password: str

@app.get("/")
def home():
    return {"msg": "Backend running"}

@app.get("/price/{symbol}")
def price(symbol: str):
    client = Client("", "")
    p = client.get_symbol_ticker(symbol=symbol)
    return p
