# несколько черновых вариантов в одном файле — код намеренно грязный

print("Hello appsec world")

def say_hello():
    msg="Hello"+" "+"appsec"+" "+"world"
    print(msg)
say_hello()

x = "Hello appsec world"
print(x)
print(x)  # дубль вывода, лишняя переменная, нет функций с аргументами
