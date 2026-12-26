# Draws a world map of US volcanoes, population and Indian cities
#
# python world-map.py      (saves WorldMap.html next to this script)

from pathlib import Path

import folium
import pandas

HERE = Path(__file__).parent

data = pandas.read_csv(HERE / "volcanoes.txt")

lat = list(data["LAT"])
lon = list(data["LON"])
ele = list(data["ELEV"])

def color_producer(elevation):
    if elevation < 1000:
        return (
            "green"  #if the volcano is less than 1000m, it should be marked as green
        )
    elif 1000 <= elevation < 3000:
        return "orange"  #if the volcano is between 1000m and 3000m, it should be marked as orange
    else:
        return "red"  #if the volcano is more than 3000m, it should be marked as red

world_map = folium.Map(location=[38.58, -99.09], zoom_start=5, tiles="OpenStreetMap")

fgv = folium.FeatureGroup(name="Volcanoes of USA")

for lt, ln, el in zip(lat, lon, ele):
    fgv.add_child(
        folium.Marker(
            location=[lt, ln],
            popup=f"{el:.0f} m",
            icon=folium.Icon(color=color_producer(el)),
        )
    )

fgp = folium.FeatureGroup(name="Population of the World")

fgp.add_child(
    folium.GeoJson(
        data=(HERE / "world.json").read_text(encoding="utf-8-sig"),
        style_function=lambda x: {
            "fillColor": "green"
            if x["properties"]["POP2005"] < 10000000
            else "orange"
            if 10000000 <= x["properties"]["POP2005"] < 20000000
            else "red"
        },
    )
)

fgc = folium.FeatureGroup(name="Indian Metropolitan Cities")

coordinates_list = [
    [28.6139, 77.209],
    [22.5726, 88.3639],
    [13.0827, 80.2707],
    [19.0760, 72.8777],
]
cities_list = ["New Delhi", "Kolkata", "Chennai", "Mumbai"]

for coordinates, cities in zip(coordinates_list, cities_list):
    fgc.add_child(
        folium.Marker(
            location=coordinates, popup=cities, icon=folium.Icon(color="green")
        )
    )

world_map.add_child(fgv)
world_map.add_child(fgp)
world_map.add_child(fgc)

#Layer Control enables you to choose different features of the map
world_map.add_child(folium.LayerControl())

output = HERE / "WorldMap.html"
world_map.save(output)
print(f"Saved {output}")
