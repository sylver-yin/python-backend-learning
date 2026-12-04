from typing import Annotated

from fastapi import (
    FastAPI,
    Path,
    Query,
)  # NOTE: Path, Query and some other classes are subclasses of a common Param class so they share a lot of same parameters we can see.

app = FastAPI()


@app.get("/items/{item_id}")
async def read_items(
    item_id: Annotated[
        int, Path(title="The ID of the item to get", gt=0, le=1000)
    ],  # NOTE: ge = Greater or Equal, gt = Greater Than, same with le and lt.
    q: str,
    size: Annotated[float, Query(gt=0, lt=10.5)],
):
    results = {"item_id": item_id}
    if q:
        results.update({"q": q})
    if size:
        results.update({"size": size})
    return results


# QUICK NOTE: Actually, Path, Query and others are not classes but functions that return instances of classes with that same name. It's made to avoid errors.
