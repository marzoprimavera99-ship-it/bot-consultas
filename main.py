{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import asyncio\
import logging\
from aiogram import Bot, Dispatcher, types\
from aiogram.filters import Command\
from aiogram.fsm.storage.memory import MemoryStorage\
\
from config import BOT_TOKEN\
from db import init_db, get_creditos\
from keyboards import menu_principal, paises\
\
logging.basicConfig(level=logging.INFO)\
bot = Bot(token=BOT_TOKEN)\
dp = Dispatcher(storage=MemoryStorage())\
\
@dp.message(Command("start"))\
async def start(message: types.Message):\
    await message.answer("\'a1Bienvenido!\\nElige:", reply_markup=menu_principal())\
\
@dp.callback_query(lambda c: c.data == "menu")\
async def menu(callback: types.CallbackQuery):\
    await callback.message.edit_text("Men\'fa:", reply_markup=menu_principal())\
\
@dp.callback_query(lambda c: c.data == "pais")\
async def pais(callback: types.CallbackQuery):\
    await callback.message.edit_text("Pa\'eds:", reply_markup=paises())\
\
@dp.callback_query(lambda c: c.data == "pais_peru")\
async def peru(callback: types.CallbackQuery):\
    await callback.message.edit_text(\
        "Per\'fa seleccionado\\n\\n"\
        "Env\'eda: `/dni 12345678`\\n\\n"\
        "API se conectar\'e1 aqu\'ed",\
        parse_mode="Markdown",\
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton("Volver", callback_data="menu")]])\
    )\
\
@dp.callback_query(lambda c: c.data == "saldo")\
async def saldo(callback: types.CallbackQuery):\
    creditos = await get_creditos(callback.from_user.id)\
    await callback.message.edit_text(\
        f"Cr\'e9ditos: \{creditos\}",\
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton("Volver", callback_data="menu")]])\
    )\
\
@dp.callback_query(lambda c: c.data == "recargar")\
async def recargar(callback: types.CallbackQuery):\
    await callback.message.edit_text(\
        "Yape: +51 987 654 321\\n"\
        f"Mensaje: `ID\{callback.from_user.id\}`",\
        parse_mode="Markdown",\
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton("Volver", callback_data="menu")]])\
    )\
\
async def main():\
    await init_db()\
    await dp.start_polling(bot)\
\
if __name__ == "__main__":\
    asyncio.run(main())}