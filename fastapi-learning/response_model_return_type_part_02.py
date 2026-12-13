from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse, RedirectResponse

app = FastAPI()

# ===RETURN A RESPONSE DIRECTLY===


@app.get("/portal")
async def get_portal_01(teleport: bool = False) -> Response:
    if teleport:
        return RedirectResponse(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    return JSONResponse(content={"message": "Here's your interdimensional portal."})


# ===ANNOTATE A RESPONSE SUBCLASS===


@app.get("/portal")
async def get_portal_02() -> RedirectResponse:
    return RedirectResponse(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")


# ===INVALID RETURN TYPE ANNOTATIONS===


@app.get("/error")
async def be_an_error(invalid_data: bool = False) -> Response | dict:
    if invalid_data:
        return RedirectResponse(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    return {"message": "Here's your interdimensional portal."}


# ===DISABLE RESPONSE MODEL===


@app.get("/nomodel", response_model=None)
async def get_no_model_data(teleport: bool = False) -> Response | dict:
    if teleport:
        return RedirectResponse(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    return JSONResponse(content={"message": "Here's your interdimensional portal."})
