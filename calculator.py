# 계산기


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        return "0으로 나눌 수 없음"
    return a / b


a = int(input("첫 번째 수: "))
b = int(input("두 번째 수: "))
op = input("기호 (+, -, /): ")

if op == "+":
    print(add(a, b))
elif op == "-":
    print(subtract(a, b))
elif op == "/":
    print(divide(a, b))
else:
    print("모르는 기호")
