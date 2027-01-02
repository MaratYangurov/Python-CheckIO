"""
Пользователь работает с текстовым редактором, который поддерживает две команды.
- WRITE - добавить текст в конце строки.
- UNDO - отменить последнюю запись неотмененную операцию записи.
Дополнительное задание - добавить команду REDO, которая возвоащает отменённое действие.
Если отменять нечего, команда игнорируется.

expected result:
'Hello Python !'
"""


def text_redactor(commands: list) -> str:
    lst_words = []
    redo_stack = []

    for command in commands:
        if command[0] == 'WRITE':
            lst_words.append(command[1])
        elif command[0] == 'UNDO' and lst_words:
            redo_stack.append(lst_words.pop())
        elif command[0] == 'REDO' and redo_stack:
            lst_words.append(redo_stack.pop())

    return "".join(lst_words)

commands = [
    ('UNDO',),
    ('WRITE', 'Hello'),
    ('WRITE', ' world'),
    ('WRITE', '!'),
    ('UNDO',),
    ('UNDO',),
    ('REDO',),
    ('REDO',),
]

print(text_redactor(commands))
