import sys
import io

# 设置标准输出为UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


#break:终结最近的外层循环，如果循环有可选的else语句也会跳过
count=0
while True:
    print(count)
    count=count+1
    if count==10:
        break

print("-------------------------------------")
#如果一个for循环被break打断，在遍历过程中，循环变量保持当前值
nums=[1,2,3,4,5,6,7,8,9]
for i in nums:
    if i>3:
        break

print("i=",i)#i=4
#continue:跳过当前循环的剩余语句，然后继续下一次循环
for i in nums:
    if i>3 and i<7:
        continue
    print(i)


print("------------break-------------------------")
def f1():
    for i in range(1,10):
        if i==5:
            break
        print("i=",i)
    print("循环结束")
f1()
print("---------------continue-------------------------")
def f2():
    for i in range(1,10):
        if i==5:
            continue
        print("i=",i)
    print("循环结束")
f2()
print("----------------return-------------------------")
def f3():
    for i in range(1,10):
        if i==5:
            return
        print("i=",i)
    print("循环结束")
f3()

print("----------------else-------------------------")
def f4():
    for i in range(1,10):
        if i==5:
            break
        print("i=",i)
    else:
        print("循环正常结束")
    print("循环结束")
f4()

