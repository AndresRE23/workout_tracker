import datetime
import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_id = os.getenv("API_ID")
api_key = os.getenv("API_KEY")
user_input = input("Tell me which exercises you did: ")

host_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
sheety_endpoint = "https://api.sheety.co/d7a82b42b43d436834fe19779b145852/myWorkouts/workouts"

headers = {
    "Content-Type": "application/json",
    "x-app-id": api_id,
    "x-app-key": api_key,
}

body = {
    "query": user_input,
    "gender": "male",
    "weight_kg": 78,
    "height_cm": 184,
    "age": 25
}

response = requests.post(host_endpoint, headers=headers, json=body)

exercises = response.json()["exercises"]

for exercise in exercises:
    body = {
        "workout": {
            "date": datetime.datetime.now().strftime("%d/%m/%Y"),
            "time": datetime.datetime.now().strftime("%H:%M:%S"),
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

    response = requests.post(sheety_endpoint, json=body)