"""
Есть старая и новая конфигурация приложения. 
Необходимо определить, какие параметры появились, какие удалены и какие изменились.

Ожидаемый результат:
{
    "added": {"timeout": 30},
    "removed": {"debug": True},
    "changed": {"port": (8080, 9090)},
}
"""


def conf_checker(old: dict, new: dict):
    res = {
    "added": {},
    "removed": {},
    "changed": {},
    }

    for key, value in new.items():
        if key not in old:
            res['added'][key] = value
        elif old[key] != value:
            res['changed'][key] = (old[key], value)

    for key, value in old.items():
        if key not in new:
            res['removed'][key] = value
        
    return res
    


old = {
    "host": "localhost",
    "port": 8080,
    "debug": True,
}

new = {
    "host": "localhost",
    "port": 9090,
    "timeout": 30,
}


print(conf_checker(old, new))