import json
from collections import Counter
import math
from PIL import Image, ImageDraw
import time
import matplotlib.cm as cm
    
def decode(lat, lng, center_lat=36.4126205, center_lng=-119.844724, zoom=7, img_width=1280, img_height=1280, scale=2):    
    TILE_SIZE = 256

    scale_factor = 2 ** zoom

    world_x = (lng + 180.0) / 360.0 * TILE_SIZE * scale_factor
    world_y = (1 - (math.log(math.tan(math.pi/4 + math.radians(lat)/2)) / math.pi)) / 2 * TILE_SIZE * scale_factor

    center_x = (center_lng + 180.0) / 360.0 * TILE_SIZE * scale_factor 
    center_y = (1 - (math.log(math.tan(math.pi/4 + math.radians(center_lat)/2)) / math.pi)) / 2 * TILE_SIZE * scale_factor

    pixel_x = (world_x - center_x) * scale + (img_width / 2)
    pixel_y = (world_y - center_y) * scale + (img_height / 2)

    return int(pixel_x), int(pixel_y)

s0 = time.perf_counter()

with open("coordinates.json", "r") as f:
    paths = json.load(f)

s1 = time.perf_counter()
print(f"Load time: {(s1 - s0):.4f}s")

segments = []
for path in paths:
    for i in range(len(path) - 1):
        point1 = decode(path[i][0], path[i][1])
        point2 = decode(path[i+1][0], path[i+1][1])
        if (point1 != point2):
            seg = tuple(sorted((point1, point2)))
            segments.append(seg)

segment_counts = Counter(segments)
max_count = max(segment_counts.values())
print(f"Most common: {segment_counts.most_common(1)}")
s2 = time.perf_counter()
print(f"Deduplication time: {(s2 - s1):.4f}s")

img = Image.open("base_map.png").convert("RGBA") 
overlay = Image.new("RGBA", img.size, (0,0,0,0))

cmap = cm.get_cmap("inferno_r")
for seg, count in segment_counts.items():
    start_px = seg[0]
    end_px = seg[1]

    scale = math.log1p(count) / math.log1p(max_count)

    rgba = cmap(scale)
    r, g, b, _ = [int(x*255) for x in rgba]
    
    alpha = int(40 + 80 * scale)
    
    width = int(1 + 50 * scale)

    seg_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    layer_draw = ImageDraw.Draw(seg_layer)
    layer_draw.line([start_px, end_px], fill=(r, g, b, alpha), width=width)

    overlay = Image.alpha_composite(overlay, seg_layer)

s3 = time.perf_counter()
print(f"Image manipulation time: {(s3 - s2):.4f}s")
result = Image.alpha_composite(img, overlay)

result.save("output_map.png")
print("Result saved output_map.png")
s4 = time.perf_counter()
print(f"Save time: {(s4 - s3):.4f}s")
