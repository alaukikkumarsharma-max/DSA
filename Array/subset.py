def dectobin(d,l):
    lists=[]
    while l>0:
        rem=d%2
        d=d//2
        lists.insert(0,rem)
        l=l-1
    return lists
import math
def subset(lists):
    ln=len(lists)
    limit=math.pow(2,ln)
    limit=int(limit)
    for i in range(limit):
        mylist=dectobin(i,ln)
        for j in range(ln):
            if mylist[j]==0:
                print("-\t",end="")
            else:
                print(f"{lists[j]}\t",end="")
        print()


a=int(input())
list=[]
for i in range(a):
    list.append(int(input()))
result=subset(list)
print(result)
