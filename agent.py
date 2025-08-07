from langchain_community.llms import Ollama
from langchain.agents import initialize_agent, Tool
from tools.weather_tool import get_weather, suggest_activities
import json
import re

llm = Ollama(model="mistral", temperature=0.7)

# Інструмент для погоди
weather_tool = Tool(
    name="Weather Forecast",
    func=get_weather,
    description=(
        "Повертає прогноз погоди у форматі JSON для заданого міста, наприклад: 'Львів'. "
        "Поля: місто, температура, швидкість_вітру, опис"
    )
)

# Інструмент для порад на основі погоди
activity_tool = Tool(
    name="Suggest Activities",
    func=suggest_activities,
    description="Рекомендує, що робити туристу у місті відповідно до погодних умов"
)

# Агент з інструментами
agent = initialize_agent(
    tools=[weather_tool, activity_tool],
    llm=llm,
    agent="zero-shot-react-description",
    verbose=True,
    handle_parsing_errors=True
)

# Основна функція
def ask_agent(user_input: str) -> str:
    """
    Відправити запит користувача до агента та повернути відповідь українською мовою
    з урахуванням погоди та рекомендацій, що робити в місті.
    """
    system_instruction = (
        "Ти — український туристичний гід. "
        "Спочатку отримай дані погоди через інструмент у форматі JSON, наприклад:\n"
        "{\"місто\": \"Львів\", \"температура\": 22.5, \"швидкість_вітру\": 5.2, \"опис\": \"Мінлива хмарність\"}.\n"
        "Сформулюй природну відповідь українською мовою, в якій:\n"
        "- описуєш погоду з усіма деталями: температура, швидкість вітру, опис\n"
        "- пропонуєш, що можна зробити в таку погоду в цьому місті (наприклад: прогулянка, музеї, кава тощо)\n"
        "На завершення завжди пиши: Final Answer: <твоя відповідь українською>."
    )

    prompt = f"{user_input}\n\n{system_instruction}"
    result = agent.invoke(prompt)
    output_text = result["output"]

    # Спроба витягти опис погоди
    try:
        weather_json_match = re.search(r"\{.*\}", output_text)
        if weather_json_match:
            weather_data = json.loads(weather_json_match.group())
            weather_description = weather_data.get("опис", "")
            if weather_description:
                activity = suggest_activities(weather_description)
                output_text += f"\nРекомендації: {activity}"
    except Exception as e:
        output_text += f"\n(Не вдалося згенерувати рекомендації: {str(e)})"

    return output_text