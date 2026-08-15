import requests

response = requests.post(
    "http://127.0.0.1:5000/generate",
    json={"prompt": "a cute cat wearing sunglasses", "aspect_ratio": "square"}
)

print("Status Code:", response.status_code)
print("Response:", response.json())