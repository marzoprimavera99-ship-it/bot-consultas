{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton\
\
def menu_principal():\
    kb = InlineKeyboardMarkup(inline_keyboard=[\
        [InlineKeyboardButton("Pa\'eds", callback_data="pais")],\
        [InlineKeyboardButton("Recargar", callback_data="recargar")],\
        [InlineKeyboardButton("Saldo", callback_data="saldo")]\
    ])\
    return kb\
\
def paises():\
    kb = InlineKeyboardMarkup(inline_keyboard=[\
        [InlineKeyboardButton("Per\'fa", callback_data="pais_peru")],\
        [InlineKeyboardButton("Volver", callback_data="menu")]\
    ])\
    return kb}