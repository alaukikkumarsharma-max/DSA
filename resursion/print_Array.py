def Array(arr,ind,n):
    if ind==len(arr):
        return
    print(arr[ind])
    Array(arr,ind+1,n)

n=int(input())
ind=0
arr=[]
for i in range(n):
    arr.append((int(input())))
result=Array(arr,ind,n)
