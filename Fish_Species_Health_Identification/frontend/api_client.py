import requests

API_URL = "http://127.0.0.1:8000/predict"

def predict_image(uploaded_file):

    files = {
        "file": (
            uploaded_file.name,          # filename
            uploaded_file.getvalue(),    # file bytes
            uploaded_file.type           # mime type
        )
    }

    response = requests.post(API_URL, files=files)

    if response.status_code == 200:
        return response.json()
    else:
        return {"error": response.text}
