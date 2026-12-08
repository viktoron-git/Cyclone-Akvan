import folium

# map = folium.Map(
#     location=[17.7, 84.9],
#     zoom_start=6
#
# )
api_key = "https://basemaps.cartocdn.com/rastertiles/voyager/15/16046/12355.png?key=cb1_5cqd_1_eab18c42f8d7c86e2a57fdab"

# the titles changes the style of the map
map = folium.Map(location=[9.0820, 8.6753],
                 zoom_start=6,
                 tiles="OpenStreetMap",)

folium.Marker(location=[9.0820, 8.6753],
              tooltip="Cyclone Akvan",
              popup="Mainland Marker",
              icon=folium.Icon(color="blue", icon="cloud")).add_to(map)

map.save("index.html")
