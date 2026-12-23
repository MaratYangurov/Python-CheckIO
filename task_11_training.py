"""
Даны две конфигурации приложения — старая и новая. 
Нужно сравнить их и вернуть словарь с тремя разделами:


{
    "added": {"ssl": True},
    "removed": {"debug": True},
    "changed": {
        "port": (8080, 9090),
        "database": {
            "changed": {"password": ("123", "456")},
            "added": {"pool_size": 10},
            "removed": {},
        },
    },
}
"""
import pprint

def compare_configs(old: dict, new: dict) -> dict:
    result = {
        "added": {},
        "removed": {},
        "changed": {},
    }

    for key, value in new.items():
        if key not in old.keys():
            result["added"] = {key: value}
        elif old[key] != value:
            if isinstance(old[key], dict) and isinstance(value, dict):
                result["changed"][key] = compare_configs(old[key], value)
            else:
                result["changed"][key] = (old[key], value)
        
    for key, value in old.items():
        if key not in new.keys():
            result["removed"] = {key: value}



    return result


old_config = {
    "host": "localhost",
    "port": 8080,
    "debug": True,
    "database": {
        "user": "admin",
        "password": "123",
    },
    "timeout": 10,
}

new_config = {
    "host": "localhost",
    "port": 9090,
    "database": {
        "user": "admin",
        "password": "456",
        "pool_size": 10,
    },
    "timeout": 30,
    "ssl": True,
}

pprint.pprint(compare_configs(old_config, new_config))