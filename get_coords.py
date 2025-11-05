import requests
import math
import random

#center: 38.259817, -121.953738

def generate_points(center):
    points = []
    for i in range(100000):
        angle = random.randint(0, 359) * math.pi / 180
        radius = math.sqrt(random.random() * 1.8)
        points.append((center[0] + radius * math.cos(angle), center[1] + radius * math.sin(angle)))
    return points

API_KEY = ""
url = "https://routes.googleapis.com/directions/v2:computeRoutes"

headers = {
    "Content-Type": "application/json",
    "X-Goog-Api-Key": API_KEY,
    "X-Goog-FieldMask": "routes.polyline.encodedPolyline"
}

origins = generate_points((38.259817, -121.953738))
destinations = generate_points((33.931348, -117.973331))

data = []

for i in range(len(origins)):
    body = {
        "origin": {"location": {"latLng": {"latitude": origins[i][0], "longitude": origins[i][1]}}},
        "destination": {"location": {"latLng": {"latitude": destinations[i][0], "longitude": destinations[i][1]}}}, 
        "travelMode": "DRIVE"
    }

    response = requests.post(url, headers=headers, json=body)
    data.append(response.json())
    try:
        encoded_polyline = data[i]["routes"][0]["polyline"]["encodedPolyline"]

        f = open("polylines.txt", "a")
        f.write(encoded_polyline + "\n")
    except:
        print(f"No response on request {i}")
        print(response.status_code)
