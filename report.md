
---

# **Project Report: NetInfo – Network Information Dashboard**

---

## **1. Introduction**

The **NetInfo project** is a web-based network information dashboard developed using **Python Flask**. Its purpose is to provide users with real-time information about their public IP address, location, ISP, timezone, coordinates, currency, and languages. This is useful for network analysis, troubleshooting, or educational purposes.

The project focuses on **simplicity, responsiveness, and real-time data retrieval** using the free API provided by **ipapi.co**.

---

## **2. Objectives**

* Display user’s current public IP address prominently.
* Show detailed network-related information: city, country, ISP, timezone, coordinates, currency, and languages.
* Provide a responsive, modern dashboard interface with cards.
* Include a **Refresh button** to fetch updated information.
* Enable access locally and, optionally, externally via tunneling (ngrok).

---

## **3. Tools and Technologies**

| Component        | Description                                                            |
| ---------------- | ---------------------------------------------------------------------- |
| **Python 3.12**  | Programming language                                                   |
| **Flask**        | Web framework for routing and templates                                |
| **Jinja2**       | Template engine for rendering HTML dynamically                         |
| **Requests**     | Python library to fetch data from ipapi.co API                         |
| **VS Code**      | IDE for development                                                    |
| **HTML/CSS**     | Frontend dashboard design                                              |
| **Google Fonts** | DM Sans font for modern look                                           |
| **ngrok**        | Optional tunneling to access locally hosted app on phone/other devices |

---

## **4. Methodology / Implementation**

1. **Project Setup**

   * Created a folder structure:

     ```
     NetInfo/
     ├── app.py
     ├── requirements.txt
     ├── README.md
     ├── venv/
     └── templates/
         └── index.html
     ```

   * Installed dependencies via:

     ```powershell
     pip install -r requirements.txt
     ```

2. **Backend (app.py)**

   * Flask route `/` fetches network info from `https://ipapi.co/json/`.
   * Extracted fields: IP, city, region, country_name, org, timezone, latitude, longitude, currency, languages.
   * Handled errors gracefully — displays "Error" if API request fails.

   ```python
   from flask import Flask, render_template
   import requests

   app = Flask(__name__)

   @app.route("/")
   def home():
       try:
           response = requests.get("https://ipapi.co/json/", timeout=5)
           response.raise_for_status()
           data = response.json()
           ip_info = {
               "ip": data.get("ip", "N/A"),
               "city": data.get("city", "N/A"),
               "region": data.get("region", "N/A"),
               "country_name": data.get("country_name", "N/A"),
               "org": data.get("org", "N/A"),
               "timezone": data.get("timezone", "N/A"),
               "latitude": data.get("latitude", "N/A"),
               "longitude": data.get("longitude", "N/A"),
               "currency": data.get("currency", "N/A"),
               "languages": data.get("languages", "N/A"),
           }
       except requests.RequestException:
           ip_info = {k: "Error" for k in ["ip","city","region","country_name","org","timezone","latitude","longitude","currency","languages"]}
       return render_template("index.html", ip_info=ip_info)

   if __name__ == "__main__":
       app.run(host="0.0.0.0", port=5000, debug=True)
   ```

3. **Frontend (index.html)**

   * Dark-themed, modern dashboard with **card grid**.
   * Hero section shows the IP address prominently.
   * Cards display city, country, ISP, timezone, coordinates, currency, and languages.
   * “Refresh” button reloads the page to get updated info.

---

## **5. Screenshots**

**Dashboard running on PC:**

![Dashboard on PC]![alt text](image.png)

---

## **6. Testing**

* Tested locally on **PC**: data displayed correctly.
* Tested via **ngrok**: dashboard accessible on phone and other devices.
* Tested **API failure** scenario: fields show `"Error"` without breaking layout.

---

## **7. Limitations**

* Free API (`ipapi.co`) may have **rate limits**, so frequent refreshes can fail.
* Dashboard is dependent on **internet connectivity**.
* Local access from other networks requires **port forwarding** or **ngrok**.

---

## **8. Conclusion**

The **NetInfo dashboard** is a functional, responsive web application that provides real-time network information. It demonstrates the use of **Python, Flask, and API integration**, while maintaining a clean, user-friendly interface. With optional tunneling, it can be accessed across devices, making it suitable for educational, troubleshooting, or demonstration purposes.

---

## **9. Future Work**

* Add **maps** showing coordinates.
* Implement **user authentication** for personalized sessions.
* Deploy to a cloud server (Render/Heroku) for permanent public access.
* Add **historical logging** of IP changes.

---
