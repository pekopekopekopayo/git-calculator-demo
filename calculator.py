# 계산기


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


a = int(input("첫 번째 수: "))
b = int(input("두 번째 수: "))
op = input("기호 (+, -, *): ")

if op == "+":
    print(add(a, b))
elif op == "-":
    print(subtract(a, b))
elif op == "*":
    print(multiply(a, b))
else:
    print("모르는 기호")
