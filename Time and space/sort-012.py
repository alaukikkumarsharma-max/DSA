arr=list(map(int,input().split()))
i=0
j=0
k=len(arr)-1
while i<=k:
    if arr[i]==1:
        i+=1
    elif arr[i]==0:
        arr[i],arr[j]=arr[j],arr[i]
        i+=1
        j+=1
    else:
        arr[i],arr[k]=arr[k],arr[i]
        k-=1
print(arr)