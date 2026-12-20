import math

EARTH_RADIUS_KM = 6371.032


def read_radians(prompt):
    return math.radians(float(input(prompt)))


print("Input coordinates of two points.")
lat1 = read_radians("Starting latitude: ")
lon1 = read_radians("Ending longitude: ")
lat2 = read_radians("Starting latitude: ")
lon2 = read_radians("Ending longitude: ")

# Сферичний закон косинусів
distance = EARTH_RADIUS_KM * math.acos(
    math.sin(lat1) * math.sin(lat2)
    + math.cos(lat1) * math.cos(lat2) * math.cos(lon1 - lon2)
)
print(f"The distance is {distance:.2f} km.")
