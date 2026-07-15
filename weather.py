import tkinter as tk
from tkinter import messagebox
import requests

# ================= API KEY ================= #

API_KEY = "f02a4bc024fec1cec9eed09025c28420"

# ================= FUNCTION ================= #

def get_weather():

    city = city_entry.get()

    # Ignore placeholder textcommit
    if city == "" or city == "Enter City Name":
        messagebox.showerror("Error", "Please enter city name")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200:
            messagebox.showerror("Error", data["message"])
            return

        # ================= WEATHER DATA ================= #

        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["main"]
        description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        # ================= DISPLAY RESULT ================= #

        result.config(
            text=
            f"📍 City: {city_name}, {country}\n\n"
            f"🌡 Temperature: {temp} °C\n\n"
            f"💧 Humidity: {humidity}%\n\n"
            f"☁ Weather: {weather}\n\n"
            f"📝 Description: {description}\n\n"
            f"🌬 Wind Speed: {wind_speed} m/s"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ================= PLACEHOLDER FUNCTIONS ================= #

def clear_placeholder(event):
    if city_entry.get() == "Enter City Name":
        city_entry.delete(0, tk.END)
        city_entry.config(fg="black")

def add_placeholder(event):
    if city_entry.get() == "":
        city_entry.insert(0, "Enter City Name")
        city_entry.config(fg="gray")

# ================= MAIN WINDOW ================= #

root = tk.Tk()
root.title("Weather App")
root.geometry("500x600")
root.config(bg="#1e1e1e")
root.resizable(False, False)

# ================= TITLE ================= #

title = tk.Label(
    root,
    text="Weather App",
    font=("Arial", 26, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# ================= ENTRY BOX ================= #

city_entry = tk.Entry(
    root,
    font=("Arial", 18),
    width=22,
    justify="center",
    fg="gray"
)

city_entry.insert(0, "Enter City Name")

city_entry.pack(pady=15)

city_entry.bind("<FocusIn>", clear_placeholder)
city_entry.bind("<FocusOut>", add_placeholder)

# ================= SEARCH BUTTON ================= #

search_btn = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 16, "bold"),
    bg="#00aaff",
    fg="white",
    activebackground="#008ecc",
    padx=10,
    pady=5,
    command=get_weather
)

search_btn.pack(pady=20)

# ================= RESULT LABEL ================= #

result = tk.Label(
    root,
    text="",
    font=("Arial", 15),
    bg="#1e1e1e",
    fg="white",
    justify="left"
)

result.pack(pady=20)

# ================= RUN APP ================= #

root.mainloop()