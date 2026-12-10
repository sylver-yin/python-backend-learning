from typing import Annotated

from fastapi import FastAPI, Header

app = FastAPI()

# ===STANDARD HEADER EXAMPLE===


@app.get("/elemts/")
async def read_elements(user_agent: Annotated[str | None, Header()] = None):
    return {"User-Agent": user_agent}


# ===DUPLICATE HEADERS===


@app.get("/items/")
async def read_items(x_token: Annotated[list[str] | None, Header()] = None):
    return {"X-Token values": x_token}
