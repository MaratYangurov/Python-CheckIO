
"""
При написании API-автотестов часто приходится доставать значения из глубоко вложенных JSON-ответов.
Необходимо реализовать функцию get_value(data, path), которая принимает  и строку с путём до нужного значения. 
Вложенность может быть произвольной. На первом этапе поддерживаются только словари.
Если какого-либо ключа нет или продолжить обход невозможно, функция должна вернуть None.

Входные данные

"""

data = {
    "user": {
        "id": 123,
        "profile": {
            "name": "Alex",
            "address": {
                "city": "Moscow"
            }
        },
        "active": False,
        "balance": 0
    }
}


def get_value(data, path):
    path_lst = path.split('.')
    res_dict = {}
    current = data
    for element in path_lst:
        if not isinstance(current, dict) or element not in current:
            return None
        current = current[element]

    print(current)
   

    
get_value(data, "user.id")
# 123

get_value(data, "user.profile.name")
# "Alex"

get_value(data, "user.profile.address.city")
# "Moscow"

get_value(data, "user.profile.age")
# None

get_value(data, "user.active")
# False

get_value(data, "user.balance")
# 0
