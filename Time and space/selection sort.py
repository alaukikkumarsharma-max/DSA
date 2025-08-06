a=list(map(int,input().split()))

for i in range(len(a)-1):
    m=i
    for j in range(1+i,len(a)):
        if a[m]>a[j]:
            m=j
    a[i],a[m]=a[m],a[i]
print(a)