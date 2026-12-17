class Indent:
    level = 0
    def __enter__(self):
        Indent.level += 1
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        Indent.level -= 1
        return False

    @classmethod
    def log(cls, message):
        prefix = "    " * cls.level
        print(f"{prefix}{message}")

print("Начало")

with Indent():
    Indent.log("Внутри блока")
    with Indent():
        Indent.log("Глубже")

print("Конец")
