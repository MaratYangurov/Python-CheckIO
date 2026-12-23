import pprint

def analyze_events(events: list) -> dict:
    """
    Анализирует события пользователей.
    
    Возвращает:
        {
            user: {
                "total_time": int,
                "actions": {action: count},
                "most_frequent": str,
                "avg_time": float,
            }
        }
    """
    stats = {}
    for user, action, duration in events:
        if user not in stats:
            stats[user] = {
                "total_time": 0,
                "actions": {},
                "count": 0,
            }

        
        actions = stats[user]["actions"]
        actions[action] = actions.get(action, 0) + 1

        stats[user]["total_time"] += duration

        stats[user]["count"] += 1

    for user, data in stats.items():
        data["most_frequent"] = max(data["actions"], key=data["actions"].get)
        data["avg_time"] = data["total_time"] / data["count"]
        del data["count"]  # ← убрать служебное поле
    
    return stats







events = [
    ("alice", "login", 10),
    ("bob", "login", 5),
    ("alice", "view", 30),
    ("alice", "view", 20),
    ("bob", "edit", 60),
    ("alice", "edit", 15),
    ("bob", "view", 25),
    ("alice", "view", 45),
    ("bob", "logout", 5),
    ("alice", "logout", 10),
]

pprint.pprint(analyze_events(events))