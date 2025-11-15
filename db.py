{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import aiosqlite\
\
DB_PATH = "users.db"\
\
async def init_db():\
    async with aiosqlite.connect(DB_PATH) as db:\
        await db.execute('''\
            CREATE TABLE IF NOT EXISTS users (\
                telegram_id INTEGER PRIMARY KEY,\
                creditos INTEGER DEFAULT 5\
            )\
        ''')\
        await db.commit()\
\
async def get_creditos(user_id):\
    async with aiosqlite.connect(DB_PATH) as db:\
        async with db.execute('SELECT creditos FROM users WHERE telegram_id = ?', (user_id,)) as cursor:\
            row = await cursor.fetchone()\
            return row[0] if row else 0}