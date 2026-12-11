# 简易计算器：输入两个数和一个运算符，输出结果
a = float(input("请输入第一个数："))
op = input("请输入运算符（+ - * /）：")
b = float(input("请输入第二个数："))

if op == "+":
    result = a + b
elif op == "-":
    result = a - b
elif op == "*":
    result = a * b
elif op == "/":
    if b == 0:
        print("除数不能为0")
        result = None
    else:
        result = a / b
else:
    print("不支持的运算符")
    result = None

if result is not None:
    print(f"{a} {op} {b} = {result}")