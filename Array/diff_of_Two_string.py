a=list(map(int,input().split()))
b=list(map(int,input().split()))
k=max(len(a),len(b))
result=[]
for i in range(k):
    result.append(0)
i=len(a)-1
j=len(b)-1
k=k-1
carry=0
while k>=0:
    d=carry
    if i>=0:
        d=d+a[i]
    if j>=0:
        d=d+b[j]
    carry=d//10
    d=d%10
    result[k-1]+=d
    i-=1
    j-=1
    k-=1
if carry>0:
    print(carry)
print(result)