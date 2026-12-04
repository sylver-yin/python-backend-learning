from fastapi import FastAPI

app = FastAPI()

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

# === DEFAULT QUERY PARAMETERS ===


@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):
    return fake_items_db[skip : limit + skip]


# ===OPTIONAL PARAMETERS===


@app.get("/items/{item_id}")
async def read_items(item_id: str, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}


# ===QUERY PARAMETER TYPE CONVERTION===


@app.get("/element/{element_id}")
async def read_element(element_id: str, q: str | None = None, short: bool = False):
    element = {"element_id": element_id}
    if q:
        element.update({"q": q})
    if not short:
        element.update(
            {"description": "This is an amazing item that has a long description."}
        )
    return element


# ===MULTIPLE PATH AND QUERY PARAMETERS===


@app.get("/users/{user_id}/fish/{fish_id}")
async def read_user_fish(
    user_id: int, fish_id: str, q: str | None = None, short: bool = False
):
    fish = {"fish_id": fish_id, "owner_id": user_id}
    if q:
        fish.update({"q": q})
    if not short:
        fish.update(
            {"description": "This is an amazing item that has a long description."}
        )
    return fish


# ===REQUIRED QUERY PARAMETERS===


@app.get("/parameters/{parameters_id}")
async def read_user_parameters(
    parameters_id: str, needy: str, skip: int = 0, limit: int = 10
):
    user_parameter = {
        "parameter": parameters_id,
        "needy": needy,
        "skip": skip,
        "limit": limit,
    }
    return user_parameter
