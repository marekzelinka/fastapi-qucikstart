import os
from datetime import datetime
from typing import Any

import anyio
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


def get_full_name(first_name: str, last_name: str):
    full_name = first_name.title() + " " + last_name.title()
    return full_name


def get_name_with_age(name: str, age: int):
    name_with_age = name + "is this old: " + str(age)
    return name_with_age


def get_items(item_a: str, item_b: int, item_c: float, item_d: bool, item_e: bytes):
    return item_a, item_b, item_c, item_d, item_d, item_e


def process_items(items: list[str]):
    for item in items:
        print(item)


def process_items2(items_t: tuple[int, int, str], items_s: set[bytes]):
    return items_t, items_s


def process_items3(prices: dict[str, float]):
    for item_name, item_price in prices.items():
        print(item_name)
        print(item_price)


def process_items4(item: int | str):
    print(item)


def say_hi(name: str | None = None):
    if name is not None:
        print(f"Hey {name}")
    else:
        print("Hello World")


class Person:
    def __init__(self, name: str):
        self.name: str = name


class User(BaseModel):
    id: int
    name: str = "John Doe"
    signup_ts: datetime | None = None
    friends: list[int] = []


external_data: dict[str, Any] = {
    "id": "123",
    "signup_ts": "2017-06-01 12:22",
    "friends": [1, "2", b"3"],
}

user = User(**external_data)
print(user)
print(user.id)


def get_person_name(one_person: Person):
    return one_person.name


print(say_hi())
print(say_hi(""))
print(say_hi("Mario"))
print(get_full_name("john", "doe"))


async def do_work(name: str) -> str:
    await anyio.sleep(1)
    return f"Hello, {name}"


async def main():
    message = await do_work(name="World")
    name = os.getenv("MY_NAME", "World")
    print(f"Hello {name} from Python")
    return message


result = anyio.run(main)


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None


@app.get("/")
async def read_post():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_price": item.price, "item_id": item_id}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
