from typing import Annotated

from fastapi import Header, FastAPI


app = FastAPI()

# ===STANDARD HEADER===


@app.get("/items/")
async def read_items(
    user_agent: Annotated[str | None, Header()] = None,
):  # NOTE: also underscore convertion can be disabled by setting the convert_underscores parameter to False; however it's better not to for many reasons!
    return {"User-Agent": user_agent}
