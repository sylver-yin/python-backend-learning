from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()


class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None


class UserIn(UserBase):
    password: str


class UserOut(UserBase):
    pass


class UserInDB(UserBase):
    hashed_password: str


def fake_password_hasher(raw_password: str):
    return "supersecret" + raw_password


def fake_save_user(user_in: UserIn):
    hashed_password = fake_password_hasher(user_in.password)
    user_in_db = UserInDB(
        **user_in.model_dump(), hashed_password=hashed_password
    )  # NOTE: Quick reminder, ".model_dump()" is packing data in a dict, and "**" is unpacking a dict, letting to work with it.
    print("User saved!... not really")
    return user_in_db


@app.post("/user/", response_model=UserOut)
async def create_user(user_in: UserIn):
    user_saved = fake_save_user(user_in)
    return user_saved


# ===UNION OR anyOf===


class BaseItem(BaseModel):
    descriptions: str
    type: str


class CarItem(BaseItem):
    type: str = "car"


class PlaneItem(BaseItem):
    type: str = "plane"
    size: int


items_01 = {
    "item1": {"description": "All my friends drive a low rider", "type": "car"},
    "item2": {
        "descriptions": "Music is my aeroplane, it's my aeroplane",
        "type": "plane",
        "size": 5,
    },
}


@app.get("/items/{item_id}", response_model=PlaneItem | CarItem)
async def read_item(item_id: str):
    return items_01[item_id]


# ===LIST OF MODELS===


class Item(BaseModel):
    name: str
    description: str


items_02 = (
    {"name": "Foo", "description": "My hero"},
    {"name": "Red", "description": "It's my aeroplane"},
)


@app.get("/items/", response_model=list[Item])
async def read_items():
    return items_02


# ===RESPONSE WITH ARBITRARY DICT (REMINDER)===


@app.get("/keyword-weights/", response_model=dict[str, float])
async def read_keyword_weights():
    return {"foo": 2.3, "bar": 3.4}
