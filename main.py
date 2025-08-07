from agent import ask_agent

def main():
    print("Ласкаво просимо до туристичного агента!")
    print("Введіть запит, наприклад: Яка погода у Парижі?")
    print("Щоб вийти, напишіть 'вихід'.")

    while True:
        user_input = input("\nВаш запит: ")
        if user_input.lower() in ["вихід", "exit", "quit"]:
            print("Дякуємо за використання агента!")
            break

        try:
            response = ask_agent(user_input)
        except Exception as e:
            response = f"Виникла помилка під час обробки запиту: {e}"

        print(f"\nВідповідь агента:\n{response}")

if __name__ == "__main__":
    main()