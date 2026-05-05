from urllib.request import urlopen


if __name__ == "__main__":
    response = urlopen("http://localhost:8081/collections/noaa-emergency-response/tiles/WebMercatorQuad/14/4294/6424?assets=cog&minzoom=14&maxzoom=15")
    assert response.status == 200, f"Expected HTTP 200 for {response.url}, got {response.status}"
    
    response = urlopen("http://localhost:8081/collections/noaa-emergency-response/tiles/WebMercatorQuad/13/2147/3212?assets=cog&minzoom=14&maxzoom=15")
    assert response.status == 400, f"Expected HTTP 400 for {response.url}, got {response.status}"

