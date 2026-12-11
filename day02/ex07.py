# 输入三位数，分别打印个/十/百位
s = input("请输入一个数字：")

# 从右往左取：个位、十位、百位、千位
print(f"个位：{s[-1]}")
print(f"十位：{s[-2] if len(s) >= 2 else '不存在'}")
print(f"百位：{s[-3] if len(s) >= 3 else '不存在'}")
print(f"千位：{s[-4] if len(s) >= 4 else '不存在'}")