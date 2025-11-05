import requests
import json
from PIL import Image, ImageDraw
import math

def get_static_map(api_key, lat, lng, zoom=14, size="640x640", filename="map.png", scale=2, map_id=""):
    url = (
        "https://maps.googleapis.com/maps/api/staticmap?"
        f"center={lat},{lng}&zoom={zoom}&scale={scale}&map_id={map_id}&size={size}&key={api_key}"
    )
    response = requests.get(url)

    if response.status_code == 200:
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"Map saved to {filename}")
    else:
        print(f"Error fetching map: {response.status_code}, {response.text}")

import math

def latlng_to_pixel(lat, lng, center_lat, center_lng, zoom=7, img_width=1280, img_height=1280):
    TILE_SIZE = 256
    
    scale = 2 ** zoom

    world_x = (lng + 180.0) / 360.0 * TILE_SIZE * scale
    world_y = (1 - (math.log(math.tan(math.pi/4 + math.radians(lat)/2)) / math.pi)) / 2 * TILE_SIZE * scale

    center_x = (center_lng + 180.0) / 360.0 * TILE_SIZE * scale
    center_y = (1 - (math.log(math.tan(math.pi/4 + math.radians(center_lat)/2)) / math.pi)) / 2 * TILE_SIZE * scale

    pixel_x = (world_x - center_x) + (img_width / 2)
    pixel_y = (world_y - center_y) + (img_height / 2)

    return int(pixel_x), int(pixel_y)

def mark_points_on_map(json_file, map_file, output_file, center_lat, center_lng, zoom, img_width=1280, img_height=1280):
    with open(json_file, "r") as f:
        data = json.load(f)

    img = Image.open(map_file)
    img = img.convert("RGBA")
    img.save("base_map.png")

    coords_list = []
    for path in data:
        overlay = Image.new("RGBA", img.size, (255, 255, 255, 0))
        draw_overlay = ImageDraw.Draw(overlay, "RGBA")
        for point in path:
            lat, lng = point
            x, y = latlng_to_pixel(lat, lng, center_lat, center_lng, zoom, img_width, img_height)
            if 0 <= x < img_width and 0 <= y < img_height:
                coords_list.append((x, y))

        draw_overlay.line(coords_list, fill=(130, 0, 255, 50), width=1, joint="curve")
        
        img = Image.alpha_composite(img, overlay)

        coords_list = []

    img.save(output_file)
    print(f"Marked map saved to {output_file}")
    img.show()

if __name__ == "__main__":
    API_KEY = ""
    latitude = 36.4126205
    longitude = -119.844724
    zoom_level = 7

    get_static_map(API_KEY, latitude, longitude, zoom=zoom_level, filename="output.png")

    mark_points_on_map("coordinates.json", "output.png", "marked_map.png", latitude, longitude, zoom_level)
