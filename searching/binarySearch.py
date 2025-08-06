arr=[10,20,30,40,50,60,70,80,90,100]
l=0
r=len(arr)-1
a=40
while l<=r:
    m=(l+r)//2
    if arr[m]<a:
        l=m+1
    elif arr[m]>a:
        r=m-1
    else:
        print(m)
        break