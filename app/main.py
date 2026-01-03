from cgitb import text
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from pydantic import BaseModel
from db_utils import connect_to_postgres, close_connection
from fastapi import FastAPI

app = FastAPI()

# to get a string like this run:
# openssl rand -hex 32
SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

class Token(BaseModel):
    access_token: str
    token_type: str


password_hash = PasswordHash.recommended()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

app = FastAPI()


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


class Category(BaseModel):
    name: str

class Product(BaseModel):
    category_id: int
    title: str
    description: text
    price: Decimal
    status: bool


@app.post("/category/")
async def create_category(category: Category) -> dict:
    try:
        post_data = category.json()
        cat_name = post_data.get("name")
        if cat_name:
            connection = connect_to_postgres()
            if connection:
                cursor = connection.cursor()
                sql = "INSERT INTO category (name) VALUES (%s)"
                val = ("John Doe")
                cursor.execute(sql, val)
                cursor.close()
                close_connection(connection)
        return {"message": "Welcome to your blog!"}
    except Exception as e:
        print("error: ", str(e))


@app.post("/product/")
async def create_product(product: Product) -> dict:
    try:
        post_data = product.json()
        category_id = post_data.get("category_id")
        title = post_data.get("title")
        description = post_data.get("description")
        price = post_data.get("price")
        status = post_data.get("status")
        if not category_id and not title:
        connection = connect_to_postgres()
        if connection:
            cursor = connection.cursor()
            sql = "INSERT INTO category (name) VALUES (%s)"
            val = ("John Doe")
            cursor.execute(sql, val)
            cursor.close()
            close_connection(connection)
        return {"message": "Welcome to your blog!"}
    except Exception as e:
        print("error: ", str(e))
