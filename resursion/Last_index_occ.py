def First_index(arr,ind,x):
    if ind==0:
        return -1
    fi=First_index(arr,ind-1,x)
    if arr[ind]==x:
        return ind
    else:
        return fi
arr=list(map(int,input().split()))
x=int(input())
n=len(arr)-1
result=First_index(arr,n,x)
print(result)