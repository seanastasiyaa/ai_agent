from transliterate import translit  # type: ignore
import requests
import json

def get_weather(city: str) -> str:
    weather_code_map = {
        0: "Ясно",
        1: "Переважно ясно",
        2: "Мінлива хмарність",
        3: "Похмуро",
        45: "Туман",
        48: "Іній",
        51: "Легка мряка",
        53: "Мряка середньої інтенсивності",
        55: "Щільна мряка",
        61: "Невеликий дощ",
        63: "Помірний дощ",
        65: "Сильний дощ",
        71: "Легкий сніг",
        73: "Помірний сніг",
        75: "Сильний сніг",
        80: "Невеликі зливи",
        81: "Помірні зливи",
        82: "Сильні зливи",
        95: "Гроза",
        96: "Гроза з невеликим градом",
        99: "Гроза з сильним градом",
    }

    try:
        city_translit = translit(city, 'ru', reversed=True)
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_translit}&count=1"
        geo_response = requests.get(geo_url)
        geo_data = geo_response.json()

        if "results" not in geo_data or not geo_data["results"]:
            return json.dumps({"error": f"Місто '{city}' не знайдено."})

        latitude = geo_data["results"][0]["latitude"]
        longitude = geo_data["results"][0]["longitude"]

        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}"
            f"&current_weather=true&timezone=auto"
        )
        weather_response = requests.get(weather_url)
        weather_data = weather_response.json()

        if "current_weather" not in weather_data:
            return json.dumps({"error": "Не вдалося отримати поточну погоду."})

        temperature = weather_data["current_weather"]["temperature"]
        windspeed = weather_data["current_weather"]["windspeed"]
        weather_code = weather_data["current_weather"]["weathercode"]
        description = weather_code_map.get(weather_code, "Невідомий стан погоди")

        return json.dumps({
            "місто": city,
            "температура": temperature,
            "швидкість_вітру": windspeed,
            "опис": description
        })

    except Exception as e:
        return json.dumps({"error": f"Помилка при запиті погоди: {str(e)}"})


def suggest_activities(weather_description: str) -> str:
    """
    Повертає рекомендації, що робити в місті залежно від опису погоди.
    """
    if "дощ" in weather_description.lower() or "злива" in weather_description.lower():
        return "Погода дощова. Рекомендуємо відвідати музей, театр або затишну кав’ярню."
    elif "сніг" in weather_description.lower():
        return "Йде сніг! Ідеальний час для зимової прогулянки або катання на ковзанах."
    elif "ясно" in weather_description.lower():
        return "Сонячна погода! Варто прогулятися парком або відвідати місцеві визначні пам’ятки."
    elif "похмуро" in weather_description.lower():
        return "Похмура погода — гарна нагода сходити в кіно або бібліотеку."
    elif "туман" in weather_description.lower():
        return "Туманно. Варто обмежитися пішими прогулянками поруч."
    else:
        return "Рекомендуємо обрати активність залежно від ваших уподобань."
