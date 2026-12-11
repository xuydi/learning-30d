# 输入年份，闰年输出True，平年输出False
year = int(input('请输入年份: '))
is_leap = year % 4 == 0 and year % 100 != 0 or year % 400 == 0
# print(f'{is_leap = }')
# 三种写法都可以，上面的是调试用法，下面是友好用法
# print('is_leap =', is_leap)
print(f'{year} 年是闰年' if is_leap else f'{year} 年不是闰年')