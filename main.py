from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
import io

app = FastAPI()

@app.post("/preview-image")
async def preview_image(file: UploadFile = File(...)):
    image_bytes = await file.read()
    image_stream = io.BytesIO(image_bytes)

    return StreamingResponse(
        image_stream,
        media_type=file.content_type
    )
