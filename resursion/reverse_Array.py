def Array(arr,ind):
    if ind==len(arr):
        return
    Array(arr,ind+1)
    print(arr[ind])
n=int(input())
arr=list(map(int,input().split()))
result=Array(arr,n)