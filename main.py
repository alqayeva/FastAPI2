from fastapi import FastAPI
import random
from pydantic import BaseModel
from typing import Optional
import sqlite3



def init_db():
    conn = sqlite3.connect("newveritabani.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS urunler(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price REAL,
        quantity INTEGER,
        category TEXT
    )
    """)

    conn.commit()
    conn.close()


app = FastAPI(on_startup=[init_db])


class Product(BaseModel):
    name: str
    price: float
    quantity: int
    category: Optional[str] = None



@app.get("/")
def read_root():
    return {
        "output": "Umutsuz durumlar yokdur umutsuz insanlar vardir",
        "durum": True,
        "tarih": None
    }


@app.get("/soz/{kisi}")
def soz(kisi: str):
    sozler = {
        "guler": "Harry Potter",
        "leyla": "Alqayeva",
        "jon": "Snow (Game of Thrones)",
        "harry": "Potter (Harry Potter)",
        "frodo": "Baggins (Lord of the Rings)",
        "tony": "Stark (Iron Man)",
        "natasha": "Romanoff (Black Widow)",
        "sherlock": "Holmes (Sherlock)",
        "katniss": "Everdeen (Hunger Games)",
        "rick": "Grimes (The Walking Dead)"
    }

    if kisi.lower() == "rastgele":
        son = random.choice(list(sozler.values()))
    else:
        son = sozler.get(kisi.lower(), "Tapilmadi")

    return {"input": kisi, "output": son}



@app.post("/product/")
def create_product(product: Product):
    product.quantity = max(0, product.quantity)

    product_dict = product.model_dump()
    product_dict["urun_var"] = product.quantity > 0

    return {"output": product_dict}



@app.post("/product/add")
def product_add(product: Product):
    conn = sqlite3.connect("newveritabani.db")
    c = conn.cursor()

    c.execute(
        "INSERT INTO urunler(name, price, quantity, category) VALUES(?,?,?,?)",
        (product.name, product.price, product.quantity, product.category)
    )

    conn.commit()
    conn.close()

    return {"output": "Product added to database"}