a=input()
a=list(a)
import math
fact=math.factorial(len(a))
mylist=[]
for i in range(fact):
    temp=i
    mem=""
    for j in range(len(a)-1,0,-1):
        q=temp//j
        r=temp%j
        mem = mem + a[r]
        a.remove(a[r])
        temp=q
    mylist.append(mem)
print(mylist)


