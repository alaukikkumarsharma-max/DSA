def Max_Array(arr,ind):
    if (ind == 1):
        return arr[0]
    return max(arr[ind - 1], Max_Array(arr, ind - 1))

arr=list(map(int,input().split()))
n=len(arr)
result=Max_Array(arr,n)
print(result)