from streamlit_js_eval import get_geolocation

loc=get_geolocation()

if loc:

    lat=loc["coords"]["latitude"]
    lon=loc["coords"]["longitude"]

    location=f"https://maps.google.com/?q={lat},{lon}"