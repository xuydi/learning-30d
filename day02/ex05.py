# 输入分数，输出优秀/良好/及格/不及格
score = float(input('请输入成绩: '))
if score >= 80:
    grade = '优秀'
elif score >= 70:
    grade = '良好'
elif score >= 60:
    grade = '及格'
else:
    grade = '不及格'
print(f'{grade = }')