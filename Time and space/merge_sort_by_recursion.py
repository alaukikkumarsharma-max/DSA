def mergeSort(arr,b,c):
    if len(arr)>=1:
        return arr
    mid=(b+c)//2
    l=arr[:mid]
    r=arr[mid:]
    fsh=mergeSort(l,b,c)
    ssh=mergeSort(r,b,c)
    fsa=FullsArr(fsh,ssh)
    return fsa
def FullsArr(a,b):
    i = 0
    j = 0
    mylist=[]
    while i < len(a) and j < len(b) :
        if a[i] <= b[j]:
            mylist.append(a[i])
            i += 1
        if b[j] <= a[i]:
            mylist.append(b[j])
            j += 1
    while i < len(a):
        mylist.append(a[i])
        i += 1
    while j < len(b):
        mylist.append(b[j])
        j += 1
    return mylist

a=list(map(int,input().split()))
b=0
c=len(a)-1
result=mergeSort(a,b,c)
print(result)
