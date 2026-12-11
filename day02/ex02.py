"""
算术运算符
把不好记的写一下
// ** % 分别是整除，幂运算，求模（余数）
a += b 意思是a=a+b
a *= a + 2 意思是a=a*(a+2)

海象运算符
print((a = 10))出不来结果，哪怕把里面的括号去了
print((a := 10))  # 10 这两个是一个结果,里面就是海象运算符
print(a)          # 10

比较运算符的优先级高于赋值运算符
比较运算符也称为关系运算符，包括==、!=、<、>、<=、>=
比较不相等用的是!=
比较运算符会产生布尔值，要么是True，要么是False
逻辑运算符有三个，分别是and、or和not,相当于与或非
flag0 = 1 == 1
flag1 = 3 > 2
flag2 = 2 < 1
flag3 = flag1 and flag2
flag4 = flag1 or flag2
flag5 = not flag0
print('flag0 =', flag0)     # flag0 = True
print('flag1 =', flag1)     # flag1 = True
print('flag2 =', flag2)     # flag2 = False
print('flag3 =', flag3)     # flag3 = False
print('flag4 =', flag4)     # flag4 = True
print('flag5 =', flag5)     # flag5 = False
print(flag1 and not flag2)  # True
print(1 > 2 or 2 == 3)      # False
"""

# 第二节小作业，输入半径，计算圆面积
import math
# math是内置模块，里面定义了pi就是圆周率
radius = float(input('请输入圆的半径: '))
perimeter = 2 * math.pi * radius
area = math.pi * radius ** 2
print(f'周长: {perimeter:.2f}')
print(f'面积: {area:.2f}')
# radius = float(input('请输入圆的半径: '))
# perimeter = 2 * 3.1416 * radius
# area = 3.1416 * radius * radius
# print('周长: %.2f' % perimeter)
# print('面积: %.2f' % area)
# %.2f是取两位小数  %.1f是一位小数  %d是取整  %s是取字符串
