from typing import Annotated, Literal

from fastapi import FastAPI, Form
from pydantic import BaseModel

app = FastAPI()

# ===PYDANTIC MODELS FOR FORMS AND FORBIDDING EXTRA FORM FIELDS===


class FormData(BaseModel):
    username: str
    password: str

    model_config = {"extra": "forbid"}


@app.post("/login/")
async def login(data: Annotated[FormData, Form()]):
    return data


# ===COMBINING FORM MODELS===


class Profile(BaseModel):
    name: str


class Preferences(BaseModel):
    tags: list[str]


@app.post("/profiles/")
async def create_profile(
    profile: Annotated[Profile, Form()],
    preferences: Annotated[Preferences, Form()],
    token: Annotated[str, Form()],
):
    return {"Profile": profile, "preferences": preferences, "token": token}


# ===OPTIONAL FORM MODELS===


class OptinalModel(BaseModel):
    name: str
    age: int


@app.post("/test/")
async def test_my_burger(
    token: Annotated[str, Form()],
    optional_model: Annotated[OptinalModel | None, Form()] = None,
):
    return {"token": token, "profile": optional_model}


# ===OPTIONAL UNIONS OF FORM MODELS===


class Person(BaseModel):
    kind: Literal["person"]
    name: str


class Company(BaseModel):
    kind: Literal["company"]
    company_name: str


@app.post("/contacts/")
async def create_contact(
    contact: Annotated[Person | Company | None, Form(discriminator="kind")] = None,
):
    return contact
