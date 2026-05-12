from flask import Flask, render_template
import requests

app = Flask(__name__)

API_URL = "https://ipinfo.io/json"

@app.route("/")
def home():
    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()
        data = response.json()
        loc = data.get("loc", "")
        latitude, longitude = "N/A", "N/A"
        if loc and "," in loc:
            latitude, longitude = loc.split(",", 1)

        ip_info = {
            "ip": data.get("ip", "N/A"),
            "city": data.get("city", "N/A"),
            "region": data.get("region", "N/A"),
            "country_name": data.get("country", data.get("country_name", "N/A")),
            "org": data.get("org", data.get("isp", "N/A")),
            "timezone": data.get("timezone", "N/A"),
            "latitude": latitude,
            "longitude": longitude,
            "currency": data.get("currency", "N/A"),
            "languages": data.get("languages", "N/A"),
        }
    except requests.RequestException:
        ip_info = {
            "ip": "Error",
            "city": "Error",
            "region": "Error",
            "country_name": "Error",
            "org": "Error",
            "timezone": "Error",
            "latitude": "Error",
            "longitude": "Error",
            "currency": "Error",
            "languages": "Error",
        }
    return render_template("index.html", ip_info=ip_info)

if __name__ == "__main__":
    app.run(debug=True)