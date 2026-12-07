print("Помощник в выборе подарка")
import os
from dotenv import load_dotenv # Загрузка настроек из файла .env
from gigachat import GigaChat
from prompts import SYSTEM_PROMPT
from gigachat.models import ChatMessage
import logging
from tools import run_agent
    
logging.basicConfig(filename="data/agent.log", level=logging.INFO)
load_dotenv(".env")
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")

messages = [
    ChatMessage(role="system", content=SYSTEM_PROMPT)
]

with open("data/chat_history.txt", "a", encoding="utf-8") as file:
    file.write("\n\n=== Новый запуск программы ===\n")

with GigaChat(
    credentials=key,
    scope=scope,
    model="GigaChat-3-Lightning",
    ca_bundle_file="data/certs/russian_trusted_root_ca_pem.crt",
    timeout=60,
) as client:

    while True:
        user_text = input("Ты: ").strip()
        command = user_text.lower()

        if not user_text:
            print("Сообщение не должно быть пустым.")
            continue

        if command == "выход":
            print("Завершение программы.")
            break

        if command == "история":
            print("История диалога:")
            for message in messages[1:]:
                print(f"{message.role}: {message.content}")
            print("Количество сообщений:", len(messages) - 1)
            continue

        if command == "очистить":
            messages = [
                ChatMessage(role="system", content=SYSTEM_PROMPT)
            ]
            print("История диалога очищена.")
            with open("data/chat_history.txt", "a", encoding="utf-8") as file:
                file.write("=== История диалога очищена ===\n")
            continue

        try:
            tool, answer, sources = run_agent(client, user_text, messages[1:])

            print("Инструмент:", tool)
            print("Помощник:")
            print(answer)
            print("Найденные источники:", sources)

            logging.info("Успех: %s", tool)

        except Exception as error:
            logging.error("Сбой: %s", type(error).__name__)
            print("Ошибка запроса. Проверьте настройки и сеть.")
            continue

        messages.append(
            ChatMessage(role="user", content=user_text)
        )

        with open("data/chat_history.txt", "a", encoding="utf-8") as file:
            file.write(f"\nТы: {user_text}\n")
            file.write(f"Помощник: {answer}\n")

        messages.append(
            ChatMessage(role="assistant", content=answer)
        )
        
        if len(messages) > 7:
            messages = [messages[0]] + messages[-6:]

        print("Количество сообщений:", len(messages))
