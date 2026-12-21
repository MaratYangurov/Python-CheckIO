"""
Пользователь блокируется, если:
- Три раза подряд вводит неправильный пароль — блокировка навсегда.
- ИЛИ вводит неправильный пароль пять раз (не обязательно подряд) — блокировка навсегда.

Успешная авторизация:
- Сбрасывает счётчик подряд идущих ошибок.
- НО НЕ сбрасывает общий счётчик ошибок (пять раз).

После блокировки все дальнейшие события пользователя игнорируются.

Нужно вернуть множество заблокированных пользователей.
"""


def find_blocked_users(attempts: list) -> set:
    users = {}
    blocked = set()
    
    for user, success in attempts:
        # Если уже заблокирован — игнорируем
        if user in blocked:
            continue
        
        # Инициализация пользователя
        if user not in users:
            users[user] = {'streak': 0, 'total': 0}
        
        state = users[user]
        
        if success:
            # Успех: сбрасываем streak, total НЕ сбрасываем
            state['streak'] = 0
        else:
            # Ошибка: увеличиваем оба счётчика
            state['streak'] += 1
            state['total'] += 1
            
            # Проверка условий блокировки
            if state['streak'] >= 3 or state['total'] >= 5:
                blocked.add(user)
    return blocked

attempts = [
    ('Alex', False),   # Alex: подряд=1, всего=1
    ('John', False),   # John: подряд=1, всего=1
    ('Alex', False),   # Alex: подряд=2, всего=2
    ('John', True),    # John: успех → подряд=0, всего=1
    ('Alex', False),   # Alex: подряд=3 → БЛОКИРОВКА!
    ('John', False),   # John: подряд=1, всего=2
    ('John', False),   # John: подряд=2, всего=3
    ('Alex', True),    # Alex: уже заблокирован → игнорируем
    ('John', False),   # John: подряд=3 → БЛОКИРОВКА!
    ('John', True),    # John: уже заблокирован → игнорируем
]


print(find_blocked_users(attempts))