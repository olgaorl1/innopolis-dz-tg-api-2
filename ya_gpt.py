import asyncio
import logging
import sys
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram import Router
from init import sdk

router = Router()

model = sdk.models.completions("yandexgpt-lite")
model = model.configure(
    temperature=0.8
)

messages = []
n = {'role': 'system', 'text': 'Ты - опытный таролог'}

class CustomMessage:
    __roles = ('user', 'system', 'assistant')

    def __init__(self, role: str, text: str):
        if role not in self.__roles:
            raise ValueError(f"Invalid role {role}")
        self._role = role
        self._text = text

    def get(self):
        return {"role": self._role, 'text': self._text}


@router.message()
async def command_message(message: Message):
    prompt = message.text
    user_message = CustomMessage('user', prompt)
    k = 0
    for i in messages:
        if message.from_user.id in i.keys():
            i[message.from_user.id].append(user_message.get())
            k = 1
            break
    if k == 0:
        messages.append({message.from_user.id: [n, user_message.get()]})

    for i in range(len(messages)):
        if message.from_user.id in messages[i].keys():
            sub = i
            break

    response = model.run(messages=messages[sub][message.from_user.id])
    text_response = response[0].text
    ai_message = CustomMessage('assistant', text_response)
    k = 0
    for i in messages:
        if message.from_user.id in i.keys():
            i[message.from_user.id].append(ai_message.get())
            k = 1
            break
    await message.answer(text_response)







