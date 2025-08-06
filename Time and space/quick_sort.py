def quicksort(arr,l,h):
    if l>=h:
        return
    pivot=arr[h]
    pi=partition(arr,pivot,l,h)
    quicksort(arr,l,pi-1)
    quicksort(arr,pi+1,h)
    return arr
def partition(arr,pivot,l,h):
    i = l
    j = l
    while i <= h:
        if arr[i] > pivot:
            i += 1
        else:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j += 1
    print(j-1)
    return j-1
a=list(map(int,input().split()))
l=0
h=len(a)-1
result=quicksort(a,l,h)
print(result)