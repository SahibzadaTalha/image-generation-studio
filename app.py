import uuid
from PIL import Image
from dotenv import load_dotenv
load_dotenv()
import os
import requests
from urllib.parse import quote
from flask import Flask, request, jsonify, render_template
import random

app = Flask(__name__)

ASPECT_RATIO_MAP = {
    "square": (1024, 1024),
    "landscape": (1344, 768),
    "portrait": (768, 1344),
}

def resolve_size(user_choice: str):
    size = ASPECT_RATIO_MAP.get(user_choice)
    if size is None:
        raise ValueError(f"Invalid aspect ratio: {user_choice}")
    return size

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    prompt = data.get("prompt")
    aspect = data.get("aspect_ratio", "square")

    try:
        width, height = resolve_size(aspect)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    url = f"https://image.pollinations.ai/prompt/{quote(prompt)}?width={width}&height={height}&nologo=true&seed={random.randint(1, 999999)}"
    print("=" * 50)
    print("PROMPT RECEIVED:", prompt)
    print("FULL URL:", url)
    print("=" * 50)

    try:
        response = requests.get(url, timeout=(3.05, 60))
        response.raise_for_status()
    except requests.exceptions.ConnectTimeout:
        return jsonify({"error": "Network issue - connect nahi ho saka"}), 503
    except requests.exceptions.ReadTimeout:
        return jsonify({"error": "Server slow hai, dobara try karein"}), 503
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500

    # TODO: response.content ko file mein save karein 
    # # Step A: unique filename banayein aur "static/generated" folder mein save karein
    filename = f"{uuid.uuid4().hex}.png"
    filepath = f"static/generated/{filename}"

    with open(filepath, "wb") as f:
        f.write(response.content)

    # Step B: Integrity verify karein (Image.open().load())
    try:
        img = Image.open(filepath)
        img.load()
    except OSError:
        os.remove(filepath)
        return jsonify({"error": "Image corrupted/truncated aayi, dobara try karein"}), 502

    return jsonify({"status": "success", "image_path": filepath})


if __name__ == "__main__":
    app.run(debug=True, port=5000)