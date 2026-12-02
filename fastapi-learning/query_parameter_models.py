from datetime import date
from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI()

# ===COMBINE QUERY PARAMETER MODELS===


class Pagination(BaseModel):
    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)


class Filters(BaseModel):
    tags: list[str] = []


@app.get("/items/")
async def read_items(
    pagination: Annotated[Pagination, Query()],
    filters: Annotated[Filters, Query()],
    search: str | None = None,
):
    return {"pagination": pagination, "filters": filters, "search": search}


# ===OPTIONAL QUERY PARAMETER MODELS===


class DateRange(BaseModel):
    start: date
    end: date


@app.get("/elements/")
async def read_elements(
    limit: int = 10, date_range: Annotated[DateRange | None, Query()] = None
):
    return {"limit": limit, "date_range": date_range}
