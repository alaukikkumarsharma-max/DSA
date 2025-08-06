arr=[10,20,30,40,50,60,70]
l=0
h=len(arr)-1
while l<h:
    temp=arr[l]
    arr[l]=arr[h]
    arr[h]=temp
    l=l+1
    h=h-1
print(arr)
