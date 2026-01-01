import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime
import pandas as pd
from PIL import Image, ImageTk
import io
import os

from background_manager import BackgroundManager   # ✅ USING YOUR FILE


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Application")
        self.root.geometry("423x630")
        self.root.resizable(False, False)

        # 🔑 API CONFIG (HTTPS REQUIRED)
        self.API_KEY = "8af405b29778cae1a97abe9ec1a3f548"
        self.BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
        self.FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

        self.temp_unit = tk.StringVar(value="C")
        self.search_history = []

        self.main_frame = ttk.Frame(self.root, padding=10)
        self.main_frame.grid(row=0, column=0, sticky="nsew")

        ttk.Label(
            self.main_frame,
            text="Weather Application",
            font=("Helvetica", 22, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=10)

        # ✅ Background Manager
        self.bg_manager = BackgroundManager(self.main_frame)

        self.create_location_section()
        self.create_weather_display()
        self.create_datetime_display()

        self.last_weather_data = None
        self.update_datetime()

    # ---------------- LOCATION ----------------
    def create_location_section(self):
        frame = ttk.LabelFrame(self.main_frame, text="Location", padding=10)
        frame.grid(row=1, column=0, columnspan=2, pady=5, sticky="ew")

        self.city_var = tk.StringVar()
        self.city_entry = ttk.Entry(frame, textvariable=self.city_var, width=30)
        self.city_entry.grid(row=0, column=0, padx=5)
        self.city_entry.bind("<Return>", lambda e: self.get_weather())

        ttk.Button(frame, text="Get Weather", command=self.get_weather).grid(row=0, column=1)

    # ---------------- WEATHER DISPLAY ----------------
    def create_weather_display(self):
        frame = ttk.LabelFrame(self.main_frame, text="Weather Info", padding=10)
        frame.grid(row=2, column=0, columnspan=2, pady=5, sticky="ew")

        self.icon_label = ttk.Label(frame)
        self.icon_label.grid(row=0, column=0, rowspan=2)

        self.temp_label = ttk.Label(frame, text="Temperature: -- °C", font=("Arial", 14))
        self.temp_label.grid(row=0, column=1, sticky="w")

        self.condition_label = ttk.Label(frame, text="Condition: --")
        self.condition_label.grid(row=1, column=1, sticky="w")

        self.humidity_label = ttk.Label(frame, text="Humidity: -- %")
        self.humidity_label.grid(row=2, column=0, sticky="w")

        self.wind_label = ttk.Label(frame, text="Wind: -- km/h")
        self.wind_label.grid(row=2, column=1, sticky="w")

    # ---------------- DATE TIME ----------------
    def create_datetime_display(self):
        frame = ttk.Frame(self.main_frame)
        frame.grid(row=3, column=0, columnspan=2, pady=5)

        self.date_label = ttk.Label(frame)
        self.date_label.grid(row=0, column=0, padx=5)

        self.time_label = ttk.Label(frame)
        self.time_label.grid(row=0, column=1, padx=5)

    # ---------------- WEATHER FETCH ----------------
    def get_weather(self):
        city = self.city_var.get().strip()
        if not city:
            messagebox.showerror("Error", "Enter city name")
            return

        params = {
            "q": city,
            "appid": self.API_KEY,
            "units": "metric"
        }

        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            data = response.json()

            if response.status_code != 200:
                messagebox.showerror("Error", data.get("message", "City not found"))
                return

            self.last_weather_data = data
            self.update_weather_display(data)

            # ✅ UPDATE BACKGROUND
            self.bg_manager.update_background(data["weather"][0]["main"])

        except requests.exceptions.RequestException:
            messagebox.showerror("Error", "Check your internet connection")

    # ---------------- UPDATE UI ----------------
    def update_weather_display(self, data):
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        condition = data["weather"][0]["main"]
        icon = data["weather"][0]["icon"]

        self.temp_label.config(text=f"Temperature: {temp} °C")
        self.condition_label.config(text=f"Condition: {condition}")
        self.humidity_label.config(text=f"Humidity: {humidity} %")
        self.wind_label.config(text=f"Wind: {wind} km/h")

        self.update_icon(icon)

    def update_icon(self, icon_code):
        try:
            url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
            img_data = requests.get(url, timeout=5).content
            img = Image.open(io.BytesIO(img_data))
            photo = ImageTk.PhotoImage(img)
            self.icon_label.config(image=photo)
            self.icon_label.image = photo
        except:
            pass

    def update_datetime(self):
        now = datetime.now()
        self.date_label.config(text=now.strftime("Date: %Y-%m-%d"))
        self.time_label.config(text=now.strftime("Time: %H:%M:%S"))
        self.root.after(1000, self.update_datetime)


# ---------------- RUN ----------------
if __name__ == "__main__":
    root = tk.Tk()
    WeatherApp(root)
    root.mainloop()
