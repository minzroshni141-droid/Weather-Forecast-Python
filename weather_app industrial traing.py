
import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import requests

# Add your NEW OpenWeatherMap API key below
API_KEY = os.getenv(
    "OPENWEATHER_API_KEY",
    "24e12ec618b7bf42059aeae670559e48"
)

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Weather Forecast App")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#172554")

        self.create_interface()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="WEATHER FORECAST",
            font=("Arial", 23, "bold"),
            bg="#172554",
            fg="white"
        )
        title.pack(pady=25)

        subtitle = tk.Label(
            self.root,
            text="Check the current weather of any city",
            font=("Arial", 11),
            bg="#172554",
            fg="#bfdbfe"
        )
        subtitle.pack(pady=5)

        self.city_entry = tk.Entry(
            self.root,
            font=("Arial", 15),
            justify="center",
            width=25,
            bd=0
        )
        self.city_entry.pack(pady=20, ipady=10)
        self.city_entry.insert(0, "Enter city name")

        self.search_button = tk.Button(
            self.root,
            text="GET WEATHER",
            font=("Arial", 12, "bold"),
            bg="#38bdf8",
            fg="#082f49",
            activebackground="#7dd3fc",
            bd=0,
            cursor="hand2",
            command=self.get_weather
        )
        self.search_button.pack(pady=10, ipadx=25, ipady=10)

        self.result_frame = tk.Frame(
            self.root,
            bg="#1e3a8a",
            padx=25,
            pady=20
        )
        self.result_frame.pack(pady=25, padx=30, fill="both", expand=True)

        self.city_label = tk.Label(
            self.result_frame,
            text="Search for a city",
            font=("Arial", 19, "bold"),
            bg="#1e3a8a",
            fg="white"
        )
        self.city_label.pack(pady=10)

        self.temperature_label = tk.Label(
            self.result_frame,
            text="-- °C",
            font=("Arial", 38, "bold"),
            bg="#1e3a8a",
            fg="#facc15"
        )
        self.temperature_label.pack(pady=10)

        self.condition_label = tk.Label(
            self.result_frame,
            text="Weather condition",
            font=("Arial", 15),
            bg="#1e3a8a",
            fg="white"
        )
        self.condition_label.pack(pady=5)

        self.details_label = tk.Label(
            self.result_frame,
            text="Humidity: --    Wind: --",
            font=("Arial", 12),
            bg="#1e3a8a",
            fg="#bfdbfe"
        )
        self.details_label.pack(pady=15)

        self.time_label = tk.Label(
            self.result_frame,
            text="",
            font=("Arial", 10),
            bg="#1e3a8a",
            fg="#bfdbfe"
        )
        self.time_label.pack(pady=5)

        footer = tk.Label(
            self.root,
            text="Powered by OpenWeatherMap",
            font=("Arial", 9),
            bg="#172554",
            fg="#93c5fd"
        )
        footer.pack(pady=10)

        self.city_entry.bind("<Return>", lambda event: self.get_weather())

    def get_weather(self):

        city = self.city_entry.get().strip()

        if not city or city == "Enter city name":
            messagebox.showwarning(
                "Input Required",
                "Please enter a city name."
            )
            return

        if not API_KEY or API_KEY == "PASTE_YOUR_NEW_API_KEY_HERE":
            messagebox.showerror(
                "API Key Missing",
                "Please add your new OpenWeatherMap API key in the code."
            )
            return

        self.search_button.config(
            text="LOADING...",
            state="disabled"
        )
        self.condition_label.config(text="Fetching weather information...")

        try:
            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }

            response = requests.get(
                BASE_URL,
                params=params,
                timeout=15
            )

            response.raise_for_status()
            data = response.json()

            self.show_weather(data)

        except requests.exceptions.Timeout:
            messagebox.showerror(
                "Timeout",
                "The weather server is taking too long. Try again."
            )

        except requests.exceptions.ConnectionError:
            messagebox.showerror(
                "Connection Error",
                "Please check your internet connection."
            )

        except requests.exceptions.HTTPError:
            if response.status_code == 404:
                messagebox.showerror(
                    "City Not Found",
                    "Please enter a valid city name."
                )
            elif response.status_code == 401:
                messagebox.showerror(
                    "Invalid API Key",
                    "Your API key is invalid or not activated."
                )
            else:
                messagebox.showerror(
                    "Weather Error",
                    f"Server returned error: {response.status_code}"
                )

        except ValueError:
            messagebox.showerror(
                "Data Error",
                "Could not read weather information."
            )

        except requests.exceptions.RequestException as error:
            messagebox.showerror(
                "Request Error",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Unexpected Error",
                str(error)
            )

        finally:
            self.search_button.config(
                text="GET WEATHER",
                state="normal"
            )

    def show_weather(self, data):

        city = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        condition = data["weather"][0]["description"].title()

        self.city_label.config(
            text=f"{city}, {country}"
        )

        self.temperature_label.config(
            text=f"{temperature:.1f} °C"
        )

        self.condition_label.config(
            text=condition
        )

        self.details_label.config(
            text=f"Feels Like: {feels_like:.1f} °C\n"
                 f"Humidity: {humidity}%\n"
                 f"Wind Speed: {wind_speed} m/s"
        )

        current_time = datetime.now().strftime("%d %B %Y | %I:%M %p")

        self.time_label.config(
            text=f"Updated: {current_time}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
