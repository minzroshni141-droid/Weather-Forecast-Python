WEATHER APP USING PYTHON
========================

PROJECT TYPE
------------
Desktop GUI application (not a website or mobile app).

TECHNOLOGIES
------------
- Python 3
- Tkinter (desktop graphical user interface)
- Requests (HTTP/API requests)
- OpenWeatherMap Current Weather API
- JSON (API response data)

FEATURES
--------
- Search weather by city name
- Current temperature in Celsius
- Feels-like temperature
- Weather condition/description
- Humidity
- Wind speed (km/h)
- Atmospheric pressure
- Visibility
- Rainfall in the last hour (when supplied by API)
- Error messages for unknown cities, invalid API keys and connection problems

SETUP ON WINDOWS
----------------
1. Install Python 3 from https://www.python.org/downloads/
   During installation, enable "Add Python to PATH".
2. Extract this ZIP file.
3. Open the extracted Weather_App_Python folder.
4. Click the address bar in File Explorer, type cmd and press Enter.
5. Install the required library:

      python -m pip install -r requirements.txt

6. Get a free API key from https://openweathermap.org/api
   Create an account and generate an API key for the Current Weather API.
   New keys may take some time to activate.
7. Open weather_app.py in Notepad or VS Code.
8. Find this line:

      API_KEY = os.getenv("OPENWEATHER_API_KEY", "YOUR_OPENWEATHERMAP_API_KEY")

   Replace YOUR_OPENWEATHERMAP_API_KEY with your own key, keeping the quotation marks.
   Do not share your API key publicly or upload it to GitHub.

9. Run the app:

      python weather_app.py

HOW TO USE
----------
1. Enter a city name, for example Chandigarh, Delhi or Mumbai.
2. Click Get Weather (or press Enter).
3. The application requests current weather data and displays the returned values.

IMPORTANT PROJECT SCOPE NOTES
-----------------------------
- This is a Python Tkinter desktop application, matching the project report.
- Current weather values are fetched live from OpenWeatherMap when a valid API key
  and internet connection are available.
- The report describes an hourly forecast as demonstration/mock data. This starter
  implementation does not pretend that mock forecast values are live predictions.
- API availability, free-tier limits and key activation are controlled by OpenWeatherMap.

TROUBLESHOOTING
---------------
- "API key required": add your API key as explained above.
- "Invalid API key": check that the key was copied correctly and has activated.
- "City not found": check the city spelling.
- Connection error: check internet access and retry.
- If "python" is not recognized, reinstall Python and enable Add Python to PATH.

PROJECT STRUCTURE
-----------------
Weather_App_Python/
|-- weather_app.py
|-- requirements.txt
|-- README.txt
|-- .gitignore
