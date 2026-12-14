import random
import telebot
from telebot import types
token = "9047448067:AAGh6cfUJtrP_Jpw0s6sY_FMZ0WqdORQUts"
bot = telebot.TeleBot(token)
player_score = 0
comp_score = 0
a = 0
b = 0
op = ""
res = 0
def get_buttons():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("+", "-", "*", "/")
    return markup
def new_round():
    global a, b, op, res
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    op = random.choice(["+", "-", "*", "/"])
    if op == "+":
        res = a + b
    elif op == "-":
        res = a - b
    elif op == "*":
        res = a * b
    elif op == "/":
        a = a * b
        res = a // b
    return f"Числа: {a} и {b}. Результат: {res}\nКакое было действие?"
@bot.message_handler(commands=["start"])
def start(message):
    global player_score, comp_score
    player_score = 0
    comp_score = 0
    text = new_round()
    bot.send_message(message.chat.id, "Игра началась!\n" + text, reply_markup=get_buttons())
@bot.message_handler(content_types=["text"])
def check(message):
    global player_score, comp_score
    answer = message.text
    if answer not in ["+", "-", "*", "/"]:
        bot.send_message(message.chat.id, "Нажми на кнопку +, -, * или /")
        return

    if answer == op:
        player_score += 1
        bot.send_message(message.chat.id, "✅ Верно! Очко тебе.")
    else:
        comp_score += 1
        bot.send_message(message.chat.id, f"❌ Неверно! Было '{op}'. Очко компу.")
    score_text = f"Счёт — Ты: {player_score} | Комп: {comp_score}"
    next_text = new_round()
    bot.send_message(message.chat.id, score_text + "\n\n" + next_text)
bot.infinity_polling()