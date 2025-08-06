def quickselection(arr,l,h,k):
    pivot=arr[h]
    pi=partition(arr,pivot,l,h)
    if k>pi:
        return quickselection(arr,pi+1,h,k)
    elif k<pi:
        return quickselection(arr,l,pi-1,k)
    else:
        return pivot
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
    return j-1
a=list(map(int,input().split()))
k=int(input())
k=k-1
l=0
h=len(a)-1
result=quickselection(a,l,h,k)
print(result)