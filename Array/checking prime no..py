a=list(map(int,input().split()))
for i in range(len(a)-1,-1,-1):
    if i%2==0:
        a.pop(i)
print(a)
