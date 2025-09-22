import sys
import io

# 设置标准输出为UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


#位置传参
def f1(a,b):
    print(a)
    print(b)

#关键字传参
def f2(name,age):
    print(name)
    print(age)


f1(1,2)
f2(name="张三",age=18)
f2(age=18,name="张三")
f2(age="zhangsan",name=18)

#函数支持默认参数和缺省参数,默认参数需要放在参数列表后面
def f3(a,c,b=2):
    print(a)
    print(c)
    print(b)

f3(1,3)


#函数支持可变参数
def sum(*args):
    print(args)
    s=0
    for i in args:
        s+=i
    print(s)

sum(1,2,3,4,5)
