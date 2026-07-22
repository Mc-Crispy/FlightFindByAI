from unittest import result
from fastapi import FastAPI
app = FastAPI()

flights = [
    {
        "from":"东京",
        "to":"首尔",
        "price":18000,
        "airline":"济州航空",
        "date":"12-8-2026",
        "flightNO":"CZ3040",
        "timeGo":"20:33",
        "timeArrive":"22:30"
    },
    {
        "from": "东京",
        "to": "曼谷",
        "price": 32000,
        "airline": "亚航",
        "date":"12-8-2026",
        "flightNO":"UO716",
        "timeGo":"22:33",
        "timeArrive":"0:30"
    },
]

@app.get("/search")

def search_flight(city:str):

    results = []

    for flight in flights:
        if flight["to"] ==city:
            result.append(flight)

    return {
        "count":len(results),
        "result":result
    }