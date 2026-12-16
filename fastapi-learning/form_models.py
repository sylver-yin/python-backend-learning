from typing import Annotated, Literal

from fastapi import FastAPI, Form, UploadFile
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
    contact_type: Literal["person"]
    name: str


class Company(BaseModel):
    contact_type: Literal["company"]
    company_name: str


@app.post("/contacts/")
async def add_contact(
    contact: Annotated[
        Person | Company | None, Form(discriminator="contact_type")
    ] = None,
):
    return contact


# ===COMBINING UNIONS OF FORM MODELS===


class Email(BaseModel):
    notification_type: Literal["email"]
    email: str


class Sms(BaseModel):
    notification_type: Literal["sms"]
    phone: str


@app.post("/your-contacts/")
async def create_contact(
    contact: Annotated[Person | Company, Form(discriminator="contact_type")],
    token: Annotated[str, Form()],
    notification: Annotated[
        Email | Sms | None, Form(discriminator="notification_type")
    ] = None,
):
    return {"token": token, "contact": contact, "notification": notification}


# ===FORM MODELS AND FILES===


class Profile(BaseModel):
    name: str


@app.post("/user-profiles/")
async def make_profile(profile: Annotated[Profile, Form()], avatar: UploadFile):
    return {"profile": profile, "avatar": avatar}
