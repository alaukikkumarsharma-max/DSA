def allindicesinarray(arr,ind,x,fsf):
    if ind==len(arr):
        return
    if arr[ind]==x:
        fsf.append(ind)
    allindicesinarray(arr,ind+1,x,fsf)
    return fsf
arr=list(map(int,input().split()))
x=int(input())
n=0
fsf=[]
result=allindicesinarray(arr,n,x,fsf)
print(result)