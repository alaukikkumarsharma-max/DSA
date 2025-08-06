arr=[10,20,20,20,20,20,20,30,40,50,60,70,80]
l=0
h=len(arr)-1
a=20
hi=0
while l<=h:
    m=(l+h)//2
    if arr[m]>a:
        h=m-1
    elif arr[m]<a:
        l=m+1
    else:
        hi=m
        h=m-1
print(hi)

