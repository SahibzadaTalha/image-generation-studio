# Image Generation Studio

A web app that turns natural language prompts into AI-generated images. Built as part of the Generative AI Engineering training track at DecodeLabs.

## Features

- Text-to-image generation from a simple web interface
- Three aspect ratio presets — square, landscape, and portrait
- Server-side timeout handling and error messages for network/API failures
- Image integrity verification before serving the result to the user
- Clean, console-inspired UI

## Tech Stack

- **Backend:** Python, Flask
- **Image generation:** Pollinations.ai (free text-to-image API)
- **Image processing:** Pillow (PIL)
- **Frontend:** HTML, CSS, vanilla JavaScript

## Project Structure

image-studio/
├── app.py
├── requirements.txt
├── static/
│ ├── favicon.svg
│ └── generated/ (generated images are saved here)
├── templates/
│ └── index.html
└── .gitignore

## Setup & Installation

1. Clone the repository
https://github.com/SahibzadaTalha/image-generation-studio

2. Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

3. Install dependencies
pip install -r requirements.txt

4. Run the app
python app.py

5. Open your browser at `http://127.0.0.1:5000`

## Usage

1. Type a description of the image you want in the prompt box
2. Choose an aspect ratio
3. Click **Generate Image**
4. The generated image appears below, and is also saved to `static/generated/`

## Notes

- Uses the free Pollinations.ai API, which limits anonymous requests to roughly one every 15 seconds. Rapid repeated requests may return a placeholder image instead of an error.

## Author

Built by [Sahibzada Talha] as part of the DecodeLabs Generative AI internship program.