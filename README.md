Інструкція запуску туристичного AI-агента

Вимоги:
Windows, macOS або Linux
Встановлений Python 3.9
Інтернет-з’єднання (для API погоди)
6+ GB вільної оперативної памʼяті (для моделі mistral)
Встановлено Ollama (для запуску LLM локально)

1. Клонувати або завантажити проєкт
https://github.com/seanastasiyaa/ai_agent.git

2. Створити та активувати віртуальне середовище
В cmd проєкту запустити:
python -m venv venv
venv\Scripts\activate     # Для Windows
# або
source venv/bin/activate  # Для Mac/Linux

*Якщо вже встановлений Python іншої версії (вище .10) потрібно встановити Python 3.9
https://www.python.org/downloads/release/python-3910/
та в терміналі проєкту запустити:
# створити середовище з вказаною версією
C:\Users\your_user_name\AppData\Local\Programs\Python\Python39\python.exe -m venv venv39

# активувати (Windows CMD)
venv39\Scripts\activate

3. Встановити залежності
pip install -r requirements.txt

4. Встановити та запустити модель Ollama
Скачати Ollama з сайту: https://ollama.com/download
Встановити його.
У терміналі компа запусти: ollama run mistral

5. Запустити веб-інтерфейс агента
В cmd проєкту запустити: streamlit run main_streamlit.py

*При першому запуску streamlit може запросити пошту. Введіть 
пошту та нажміть Enter, після цього автоматично відкриється web UI агента

6. Щоб зупинити роботу: У терміналі натиснути Ctrl+C або закрити вікно Streamlit.