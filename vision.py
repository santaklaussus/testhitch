import os
import requests
from google.cloud import vision

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'vision_key.json'

def detect_text(url):
    client = vision.ImageAnnotatorClient()

    
    # Download from URL
    response_img = requests.get(url)
    content = response_img.content
    

    image = vision.Image(content=content)
    response = client.text_detection(image=image)

    if response.error.message:
        raise Exception(
            f"{response.error.message}\nПодробнее: https://cloud.google.com/apis/design/errors"
        )

    return response.text_annotations[0].description if response.text_annotations else ""