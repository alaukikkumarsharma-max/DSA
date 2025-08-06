a=list(map(int,input().split()))
for i in range(len(a)-1):
    for j in range(1,len(a)-i):
        if a[j-1]>a[j]:
            a[j-1],a[j]=a[j],a[j-1]
print(a)