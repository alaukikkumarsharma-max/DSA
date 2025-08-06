a=input().split()
k=int(input())
if k<0:
    k=k+len(a)
elif k>len(a):
    k=len(a)%k
p1=a[0:len(a)-k]
p2=a[len(a)-k:len(a)]
p1.reverse()
p2.reverse()
p1.extend(p2)
p1.reverse()
print(p1)
