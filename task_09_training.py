"""
    Пользователь блокируется, если три раза подряд вводит неправильный пароль.
    Успешная авторизация сбрасывает счетчик.
    После блокировки все дальнейшие события пользователя игнарируются. 

    Нужно вернуть множество заблокированных пользователей.
"""

def autorization(attempts):
    result = set()
    counters = {} 
    for user, success in attempts:
        # 1. Пропустить, если уже заблокирован
        if user in result:
            continue
        # 2. Успешная авторизация — сброс счётчика
        if success:
            counters[user] = 0
            continue
        # 3. Неудачная — увеличить счётчик
        counters[user] = counters.get(user, 0) + 1
        # 4. Три подряд — блокировка
        if counters[user] == 3:
            result.add(user)

    return result




attempts = [
    ('Alex', False),
    ('John', False),
    ('Alex', False),
    ('John', True),
    ('Alex', False),
    ('John', False),
    ('John', False),
    ('Alex', True),
]


print(autorization(attempts))