from typing import Annotated

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse

app = FastAPI()

# ===DEFINE FILE PARAMETERS===


@app.post("/files/")
async def create_file(
    file: Annotated[bytes, File()],
):  # NOTE: This lets us to work with file as standard byte type object
    return {"file_size": len(file)}


@app.post("/uploadfile")
async def create_upload_file(
    file: UploadFile,
):  # NOTE: But this lets us to work with file as UploadFile, meaning it will have file-like async interface
    return {"filename": file.filename}


# ===OPTIONAL FILE UPLOAD===


@app.post("/newfiles/")
async def create_new_file(file: Annotated[bytes | None, File()] = None):
    if not file:
        return {"message": "No file sent"}
    else:
        return {"file_size": len(file)}


@app.post("/newupload/")
async def create_new_uploadfile(file: UploadFile | None = None):
    if not file:
        return {"message": "No upload file sent"}
    else:
        return {"file_name": file.filename}


# ===ADDITIONAL METADATA===


@app.post("/cats/")
async def send_cat_picture(
    file: Annotated[bytes, File(description="A byte file of kitties")],
):
    return {"file_size": len(file)}


@app.post("/dogs/")
async def upload_dog_picture(
    file: Annotated[
        UploadFile,
        File(title="uploadfile file", description="a file read as UploadFile"),
    ],
):
    return {"filename": file.filename}


# ===MULTIPLE FILE UPLOADS AND WITH METADATA===


@app.post("/files/")
async def create_scary_pumpkin(
    files: Annotated[list[bytes], File(description="scary pumpkins pictures")],
):
    return {"file_size": [len(file) for file in files]}


@app.post("/uploadfiles/")
async def upload_low_effort_visit_card(
    files: Annotated[
        list[UploadFile], File(description="low effort visit cards clients upload")
    ],
):
    return {"filename": [file.filename for file in files]}


@app.get("/")
async def main():
    content = """
<body>
<form action="/files/" enctype="multipart/form-data" method="post">
<input name="files" type="file" multiple>
<input type="submit">
</form>
<form action="/uploadfiles/" enctype="multipart/form-data" method="post">
<input name="files" type="file" multiple>
<input type="submit">
</form>
</body>
    """
    return HTMLResponse(content=content)
