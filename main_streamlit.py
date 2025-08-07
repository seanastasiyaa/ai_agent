import streamlit as st  # type: ignore
from agent import ask_agent  # функція для отримання відповіді

st.set_page_config(page_title="AI Агент", layout="centered")

st.title("🧠 Твій розумний туристичний гід")

# Інструкція для користувача
st.markdown("Напиши питання. Наприклад: **Яка погода в Одесі?**")

# Поле для вводу
user_input = st.text_input("Ваше питання:")

if st.button("Запитати"):
    if user_input.strip() == "":
        st.warning("Будь ласка, введіть питання.")
    else:
        with st.spinner("Обробка..."):
            response = ask_agent(user_input + "\n\nВідповідай українською мовою.")
        st.success("Відповідь агента:")
        st.write(response)