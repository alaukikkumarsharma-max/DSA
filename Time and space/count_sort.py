arr=list(map(int,input().split()))
a=min(arr)
b=max(arr)
size=b-a+1
farr=[]
for i in range(size):
    farr.append(0)
for i in range(len(arr)):
    idx=arr[i] - a
    farr[idx]=farr[idx]+1
for i in range(1,len(farr)):
    farr[i] = farr[i] + farr[i-1]
print(farr)
ans=[]
for i in range(len(arr)):
    ans.append(0)
for i in range(len(arr)-1,-1,-1):
    val=arr[i]
    pos=farr[val-a]
    idx=pos-1
    ans[idx]=val
    farr[val-a]-=1
for i in range(len(ans)):
    arr[i]=ans[i]
print(arr)
