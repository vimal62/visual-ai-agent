from fastapi import FastAPI
from pydantic import BaseModel
import base64
from pathlib import Path
from datetime import datetime

from vision import analyze_image

app = FastAPI()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


class Screenshot(BaseModel):
    title: str
    url: str
    image: str


@app.get("/")
def home():
    return {
        "message": "Visual AI Backend Running 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "OK"
    }


@app.post("/activity")
def activity(data: Screenshot):

    # Remove Base64 header
    image_data = data.image.split(",")[1]

    # Decode image
    image_bytes = base64.b64decode(image_data)

    # Create filename
    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

    filepath = UPLOAD_DIR / filename

    # Save image
    with open(filepath, "wb") as file:
        file.write(image_bytes)

    # AI Analysis
    summary = analyze_image(
    str(filepath),
    data.title,
    data.url
)

    print("\n========== Activity ==========")
    print("Title :", data.title)
    print("URL   :", data.url)
    print("Saved :", filepath)
    print("AI Summary :", summary)
    print("==============================\n")

    return {
        "message": "Screenshot Saved Successfully",
        "filename": filename,
        "summary": summary
    }