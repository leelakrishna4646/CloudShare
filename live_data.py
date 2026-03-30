import requests
import json
import random
from datetime import datetime

url = "https://api.powerbi.com/beta/5633aa71-3227-413a-9b93-cf8700178bd8/datasets/f86aef16-9466-437b-a7a4-147fb066fea6/rows?ScenarioId=Signup&experience=power-bi&key=nd2WnaB0giLdvno2aQn66ZVuwyfIUaf%2BTuvu%2F9IT4tN7qWvfLSVHaA1QkyyxFR%2BifLRwIHyiwib3vK6GKtEGtQ%3D%3D"

data = [{
    "Temperature": random.randint(20,35),
    "Humidity": random.randint(50,90),
    "Rainfall": random.random(),
    "Traffic": random.randint(10,90),
    "Population": random.randint(100000,500000),
    "AQI": random.randint(50,150),
    "Water": random.randint(60,100),
    "Electricity": random.randint(20,80),
    "Zone": "Zone1",
    "Latitude": 17.385,
    "Longitude": 78.486,
    "Time": str(datetime.now())
}]

requests.post(url, data=json.dumps(data))