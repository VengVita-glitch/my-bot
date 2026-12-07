import random
print("Тут будет игра")
print('Мое дз')
points = {
    'comp': 0,
    'player': 0
}
print("Угадай действие! Вводи +, -, *, /. Для выхода напиши 'выход'.\n")
while True:
    a = random.randint(1, 100)
    b = random.randint(1, 100)
    op = random.choice(['+', '-', '*', '/'])
    if op == '+':
        res = a + b
    elif op == '-':
        res = a - b
    elif op == '*':
        res = a * b
    elif op == '/':
        a = a * b
        res = a // b
    print(f"Числа: {a} и {b}. Результат: {res}")
    answer = input("Какое было действие? (+, -, *, / -> ").strip()
    if answer.lower() == "выход":
        break
    is_correct = False
    if answer == '+' and a + b == res:
        is_correct = True
    elif answer == '-' and a - b == res:
        is_correct = True
    elif answer == '*' and a * b == res:
        is_correct = True
    elif answer == '/' and a / b == res:
        is_correct = True
    if is_correct:
        points['player'] += 1
        print('Верно! Очко тебе.')
    else:
        points['comp'] += 1
        print(f"Неверно! Было действие  '{op}'. Очко компьютеру")
    print(f"Счёт — Ты: {points['player']} | Компьютер: {points['comp']}\n" + "-" * 30)
    print(f"\nИгра окончена! Итоговый счёт — Ты: {points['player']} | Компьютер: {points['comp']}")
print("Конец")
print("Конец игры11")