# ctrl+/就是#字符加空格，是快捷键，直接注释
"""
这里是两对双引号便能出来的结果，当然三个单引号效果一样
颜色都不会和注释一样变灰
因为都是没有被赋值，也没有使用的字符串字面量
语法身份不同，不是官方注释，官方只有#
能当注释用，运行会忽略，双引号叫docstring
"""
# print('hello,world')
# print('goodbye,world')

"""
使用变量保存数据并进行加减乘除运算

"""
# a = 45        # 定义变量a，赋值45
# b = 12        # 定义变量b，赋值12
# print(a, b)   # 45 12
# print(a + b)  # 57
# print(a - b)  # 33
# print(a * b)  # 540
# print(a / b)  # 3.75

"""
使用type函数检查变量的类型

"""
# a = 100
# b = 123.45
# c = 'hello, world'
# d = True
# print(type(a))  # <class 'int'>
# print(type(b))  # <class 'float'>
# print(type(c))  # <class 'str'>
# print(type(d))  # <class 'bool'>

"""
变量的类型转换操作
"""
# a = 100
# b = 123.45
# c = '123'
# d = '100'
# e = '123.45'
# f = 'hello, world'
# g = True
# print(float(a))         # int类型的100转成float，输出100.0
# print(int(b))           # float类型的123.45转成int，输出123
# print(int(c))           # str类型的'123'转成int，输出123
# print(int(c, base=16))  # str类型的'123'按十六进制转成int，输出291
# print(int(d, base=2))   # str类型的'100'按二进制转成int，输出4
# print(float(e))         # str类型的'123.45'转成float，输出123.45
# print(bool(f))          # str类型的'hello, world'转成bool，输出True
# print(int(g))           # bool类型的True转成int，输出1
# print(chr(a))           # int类型的100转成str，输出'd'
# print(ord('d'))         # str类型的'd'转成int，输出100

# 在这里说明一下单引号和双引号都能代表字符串，单引号更省事，减少转义
# 如果单引号里面有双引号不必像双引号里面为避免错意思，另外加反斜杠
# a = '他说: "你好"'  a =  "他说：\"你好\""

# 下面是我的今日作业：用变量存姓名/年龄/身高并打印
a = '徐迪'
b = 24
c = 165.4
print("姓名：", a)
print("年龄：", b)
print("身高：", c, "cm")