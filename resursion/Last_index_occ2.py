def First_index(arr,ind,x):
    if ind==len(arr):
        return -1
    fi=First_index(arr,ind+1,x)
    if fi==-1:
        if arr[ind]==x:
            return ind
        else:
            return -1
    else:
        return fi
arr=list(map(int,input().split()))
x=int(input())
n=0
result=First_index(arr,n,x)
print(result)