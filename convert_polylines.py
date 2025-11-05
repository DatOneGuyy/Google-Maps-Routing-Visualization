import json

def decode_polyline(polyline_str):
    index, lat, lng = 0, 0, 0
    coordinates = []

    while index < len(polyline_str):
        shift, result = 0, 0
        while True:
            b = ord(polyline_str[index]) - 63
            index += 1
            result |= (b & 0x1F) << shift
            shift += 5
            if b < 0x20:
                break
        delta_lat = ~(result >> 1) if result & 1 else (result >> 1)
        lat += delta_lat

        shift, result = 0, 0
        while True:
            b = ord(polyline_str[index]) - 63
            index += 1
            result |= (b & 0x1F) << shift
            shift += 5
            if b < 0x20:
                break
        delta_lng = ~(result >> 1) if result & 1 else (result >> 1)
        lng += delta_lng

        coordinates.append([lat / 1e5, lng / 1e5])

    return coordinates


def decode_file(input_file, output_file):
    decoded_routes = []

    with open(input_file, "r") as f:
        for line in f:
            polyline_str = line.strip()
            coords = decode_polyline(polyline_str)
            decoded_routes.append(coords)

    with open(output_file, "w") as f:
        json.dump(decoded_routes, f, indent=2)


if __name__ == "__main__":
    input_filename = "polylines.txt"
    output_filename = "coordinates.json"

    decode_file(input_filename, output_filename)
    print(f"Decoded coordinates saved to {output_filename}")
