from typing import Annotated

from fastapi import FastAPI, Form

app = FastAPI()

# ===DEFINE FORM PARAMETERS===


@app.post("/login/")
async def login(username: Annotated[str, Form()], password: Annotated[str, Form()]):
    return {"username": username}


# ===BOOLEAN FORM FIELDS===


@app.post("/preferences/")
async def update_preferences(subscribe: Annotated[bool, Form()] = False):
    return {
        "subscribe": subscribe
    }  # NOTE: This will return "off". Default value of checked checkbox is "on". FastAPI takes "True" as "on"
