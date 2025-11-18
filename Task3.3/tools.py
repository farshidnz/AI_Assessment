from langchain.tools import tool

@tool
def search_flights(origin: str, destination: str, date: str, budget: float) -> str:
    """Search for flights from origin to destination on date within budget."""
    # Mock flight data
    flights = [
        {"airline": "Air New Zealand", "price": 200, "departure_time": "10:00 AM", "arrival_time": "12:00 PM"},
        {"airline": "Jetstar", "price": 150, "departure_time": "2:00 PM", "arrival_time": "4:00 PM"},
        {"airline": "Qantas", "price": 250, "departure_time": "6:00 PM", "arrival_time": "8:00 PM"}
    ]
    affordable_flights = [f for f in flights if f['price'] <= budget]
    return str(affordable_flights)

@tool
def get_weather(city: str, date: str) -> str:
    """Get weather forecast for city on date."""
    # Mock weather data
    weather_data = {
        "Auckland": "Sunny, 22°C, light winds",
        "Wellington": "Cloudy, 18°C, possible rain",
        "Christchurch": "Clear, 20°C"
    }
    weather = weather_data.get(city, "Weather data not available")
    return f"Weather in {city} on {date}: {weather}"

@tool
def get_attractions(city: str) -> str:
    """Get list of attractions in city with entry costs."""
    # Mock attractions data
    attractions_db = {
        "Auckland": [
            {"name": "Sky Tower", "cost": 30, "description": "Iconic tower with views"},
            {"name": "Auckland Museum", "cost": 25, "description": "History and culture"},
            {"name": " Auckland Zoo", "cost": 35, "description": "Animal exhibits"}
        ],
        "Wellington": [
            {"name": "Te Papa Museum", "cost": 0, "description": "National museum"},
            {"name": "Wellington Zoo", "cost": 20, "description": "Zoo with Kiwi birds"}
        ]
    }
    attractions = attractions_db.get(city, [])
    return str(attractions)