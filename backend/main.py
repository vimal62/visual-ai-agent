from fastapi import FastAPI
from pydantic import BaseModel
import base64
from datetime import datetime
from pathlib import Path

app = FastAPI()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


class Screenshot(BaseModel):
    title: str
    url: str
    image: str


@app.post("/activity")
def activity(data: Screenshot):

    image_data = data.image.split(",")[1]

    image_bytes = base64.b64decode(image_data)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

    filepath = UPLOAD_DIR / filename

    with open(filepath, "wb") as file:
        file.write(image_bytes)

    print("\n========== Activity ==========")
    print("Title :", data.title)
    print("URL   :", data.url)
    print("Saved :", filepath)
    print("==============================")

    return {
        "message": "Screenshot Saved",
        "filename": filename
    }