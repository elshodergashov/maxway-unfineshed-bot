from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from database.db_api import Database


TOKEN = "7985394961:AAGQhp2t0U2fAXkRlL-BA2c3_8RfpRPZOVw"
ADMIN = 1177054949
dp = Dispatcher()
baza = Database('database/main.db')
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))


