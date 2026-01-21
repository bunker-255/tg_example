import telebot
from telebot import types

bot = telebot.TeleBot(open("TOKEN").read().strip(), parse_mode="HTML")

ikmarkup = types.InlineKeyboardMarkup
kmarkup = types.ReplyKeyboardMarkup
btn = types.KeyboardButton
ibtn = types.InlineKeyboardButton


