from aiogram.filters import Command
from aiogram import Router
from aiogram.types import Message
from os import getenv

router = Router()
# Проверяем, включен ли модуль администрирования
ADMIN_ENABLE = getenv("ADMIN_ENABLE", "False") == "True"

# Глобальная переменная для хранения контекста пользователей
from ya_gpt import messages

# Функция для получения информации о контексте пользователя
@router.message(Command(commands=['context', 'clear_context']))
async def get_context(message: Message):
    if 'clear_context' in message.text:
        user_id = message.from_user.id

        k = 0
        for i in messages:
            if user_id in i.keys():
                k = 1
                break

        if k == 0:
            await message.reply("Контекст отсутствует.")
            return

        for i in range(len(messages)):
            if message.from_user.id in messages[i].keys():
                sub = i
                break

        context_data = messages[sub][user_id]
        system_message = messages.pop(sub)[user_id][0]

        messages.append({message.from_user.id: [system_message]})
        await message.reply("Контекст был очищен.")


    elif 'context' in message.text:
        user_id = message.from_user.id
        k = 0
        for i in messages:
            if user_id in i.keys():
                k = 1
                break

        if k == 0:
            await message.reply("Контекст отсутствует.")
            return

        for i in range(len(messages)):
            if message.from_user.id in messages[i].keys():
                sub = i
                break

        context_data = messages[sub][user_id]
        messages_count = 0
        words_count = 0
        for i in context_data:
            if ('role', 'user') in i.items():
                messages_count += 1
                words_count += len([j for j in i['text'].split()])

        response = f"Количество сообщений: {messages_count}\nКоличество слов в контексте: {words_count}"
        await message.reply(response)
