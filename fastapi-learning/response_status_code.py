from fastapi import FastAPI, status

app = FastAPI()


@app.post("/items/", status_code=201)
async def create_items(name: str):
    return {"name": name}


# NOTE: It's easier to user THIS ^^^ one, however I can use both anyway.


@app.post("/messages/", status_code=status.HTTP_201_CREATED)
async def send_message(message: str):
    return {"message": message}
