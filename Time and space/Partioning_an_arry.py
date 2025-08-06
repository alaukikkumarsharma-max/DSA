arr=list(map(int,input().split()))
p=arr[-1]
i=0
j=0
while i<len(arr):
    if arr[i]>=p:
        i+=1
    else:
        arr[i],arr[j]=arr[j],arr[i]
        i+=1
        j+=1
print(arr)
#<pivod,pivod , even-sapartion, 0-1 sepration 0-non-zero sepration
