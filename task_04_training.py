from functools import wraps


def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f'Вызов №{wrapper.count}')
        wrapper.count += 1
        return func(*args, **kwargs)
    wrapper.count = 1
    return wrapper


@count_calls
def say_hello(name):
    print(f"Привет, {name}!")


say_hello("Анна")
say_hello("Иван")
say_hello("Мария")

# Вызов №1
# Привет, Анна!
# Вызов №2
# Привет, Иван!
# Вызов №3
# Привет, Мария!