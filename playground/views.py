# playground/views.py
from django.shortcuts import render
from django.http import JsonResponse
import cv2
import numpy as np
import base64
from . import predictor  # Import your new predictor file

# This view is your simple HTML page
def say_hello(request):
    return render(request, "hello.html", {'name': 'Kurt'})


def about_us(request):
    return render(request, "about.html")

def detection_page(request):
    return render(request, "detection.html")

# THIS IS YOUR NEW API VIEW
def process_frame(request):
    if request.method == 'POST':
        # Get the image data from the 'image' field in the POST request
        image_data = request.POST.get('image')
        
        # Decode the base64 image
        try:
            # Clean up the base64 string
            header, data = image_data.split(';base64,')
            image_bytes = base64.b64decode(data)
            
            # Convert bytes to a numpy array
            np_arr = np.frombuffer(image_bytes, np.uint8)
            
            # Convert numpy array to an OpenCV image
            frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        except Exception as e:
            return JsonResponse({'prediction': f'Image Error: {e}'})

        # Get the prediction from your predictor.py
        prediction_text = predictor.get_prediction(frame)

        # Send the prediction back as JSON
        return JsonResponse({'prediction': prediction_text})

    return JsonResponse({'error': 'POST request required.'}, status=400)