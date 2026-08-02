from fastapi import FastAPI
from pydantic import BaseModel
import base64
from pathlib import Path
from datetime import datetime

from vision import analyze_image
from database import activities

app = FastAPI()

# Create uploads folder if it doesn't exist
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


# Request Model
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

    # Create unique filename
    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

    filepath = UPLOAD_DIR / filename

    # Save screenshot
    with open(filepath, "wb") as file:
        file.write(image_bytes)

    # Analyze screenshot using Ollama
    summary = analyze_image(
        str(filepath),
        data.title,
        data.url
    )

    # Store in MongoDB
    activity_data = {
        "title": data.title,
        "url": data.url,
        "summary": summary,
        "image": str(filepath),
        "timestamp": datetime.now()
    }

    activities.insert_one(activity_data)

    print("\n========== Activity ==========")
    print("Title      :", data.title)
    print("URL        :", data.url)
    print("Saved      :", filepath)
    print("AI Summary :", summary)
    print("==============================\n")

    return {
        "message": "Activity Saved Successfully",
        "title": data.title,
        "url": data.url,
        "filename": filename,
        "summary": summary
    }


@app.get("/activities")
def get_activities():

    result = []

    for activity in activities.find():

        activity["_id"] = str(activity["_id"])

        activity["timestamp"] = str(activity["timestamp"])

        result.append(activity)

    return result