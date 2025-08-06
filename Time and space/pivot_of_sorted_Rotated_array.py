arr=list(map(int,input().split()))
l=0
h=len(arr)-1
while l<h:
    mid=(l+h)//2
    if arr[mid]<arr[h]:
        h=mid
    else:
        l=mid+1
print(l+1)